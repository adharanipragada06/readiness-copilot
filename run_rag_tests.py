"""run_rag_tests.py: run the policy question set and score every answer.

Each question in tests/rag-questions.json says whether it should be answered or
declined, which policy sections the answer should cite, and a few key words.
This script runs answer.py's retrieval and Claude call for each question,
scores the result, and writes tests/rag-results.md.

Scoring:
  SUPPORTED    answered, cited the expected sections, every citation was retrieved
  UNSUPPORTED  answered with a wrong or missing citation, an invented citation,
               missing key words, or answered a question that should be declined
  DECLINED     no section was retrieved, or Claude said the policy has no answer

A result is correct when SUPPORTED matches an "answer" question, or DECLINED
matches a "decline" question.

Usage:
  python run_rag_tests.py
"""
import json
import re
import time
from datetime import date
from pathlib import Path

import yaml
from dotenv import load_dotenv

import answer  # reuses retrieve(), ask_claude() and parse_answer()

QUESTIONS_FILE = Path("tests/rag-questions.json")
RESULTS_FILE = Path("tests/rag-results.md")

# answer.retrieve() loads the embedding model on every call. Cache it here so
# the whole run loads it once. answer.py itself is not changed.
_real_model_class = answer.SentenceTransformer
_model_cache = {}


def _cached_model(name):
    if name not in _model_cache:
        _model_cache[name] = _real_model_class(name)
    return _model_cache[name]


answer.SentenceTransformer = _cached_model


def section_number(heading):
    """'5. Rollback plan (R3)' -> 5. Returns None if the heading has no number."""
    match = re.match(r"\s*(\d+)\.", heading)
    return int(match.group(1)) if match else None


def run_question(question, config):
    """Run one question. Returns a dict describing what happened."""
    start = time.time()
    sections = answer.retrieve(question, config)
    retrieved = [s["section"] for s in sections]
    result = {"retrieved": retrieved, "answerable": True, "answer": "", "citations": [], "tokens_in": 0, "tokens_out": 0, "error": ""}

    if sections:
        try:
            text, usage = answer.ask_claude(question, sections)
            data = answer.parse_answer(text)
            result["answerable"] = data.get("answerable") is not False
            result["answer"] = str(data.get("answer", ""))
            result["citations"] = list(data.get("citations", []))
            result["tokens_in"] = usage.input_tokens
            result["tokens_out"] = usage.output_tokens
        except Exception as error:  # a failed call or unreadable JSON counts as a failure
            result["error"] = f"{type(error).__name__}: {error}"
    result["seconds"] = time.time() - start
    return result


def score(case, result):
    """Return (status, correct, invented_count, reasons)."""
    retrieved = set(result["retrieved"])
    citations = result["citations"]
    invented = [c for c in citations if c not in retrieved]
    reasons = []

    if result["error"]:
        return "UNSUPPORTED", False, len(invented), [f"error: {result['error']}"]

    # Declined: nothing retrieved, or Claude said the sections do not contain the answer.
    # Claude may still cite a section while declining, so the answerable flag decides.
    declined = (not result["retrieved"]) or (not result["answerable"]) or (not citations)

    if case["expect"] == "decline":
        if declined:
            return "DECLINED", True, len(invented), []
        return "UNSUPPORTED", False, len(invented), ["answered a question that should be declined"]

    if declined:
        if not result["retrieved"]:
            why = "nothing retrieved"
        elif not result["answerable"]:
            why = "Claude said the sections do not contain the answer"
        else:
            why = "Claude gave no citations"
        return "DECLINED", False, len(invented), [f"declined a question that has an answer ({why})"]

    cited = {section_number(c) for c in citations if c in retrieved}
    missing = [n for n in case["cite_all"] if n not in cited]
    if missing:
        reasons.append(f"did not cite section(s) {missing}")
    if case["cite_any"] and not any(n in cited for n in case["cite_any"]):
        reasons.append(f"cited none of sections {case['cite_any']}")
    if invented:
        reasons.append(f"cited sections that were not retrieved: {invented}")
    lowered = result["answer"].lower()
    absent = [k for k in case["keywords"] if k.lower() not in lowered]
    if absent:
        reasons.append(f"keyword check only, missing {absent}")

    if reasons:
        return "UNSUPPORTED", False, len(invented), reasons
    return "SUPPORTED", True, len(invented), []


def main():
    load_dotenv()
    config = yaml.safe_load(Path("chunking.yaml").read_text(encoding="utf-8"))
    cases = json.loads(QUESTIONS_FILE.read_text(encoding="utf-8"))

    print("Loading the embedding model once...")
    _cached_model(config["embedding_model"])
    print(f"Running {len(cases)} questions...\n")

    rows = []
    for case in cases:
        result = run_question(case["question"], config)
        status, correct, invented, reasons = score(case, result)
        rows.append((case, result, status, correct, invented, reasons))
        mark = "OK   " if correct else "CHECK"
        print(f"{mark} {case['id']:>2}. {case['question'][:52]:<52} {status:<11} {result['seconds']:.1f}s")
        for reason in reasons:
            print(f"        {reason}")

    total = len(rows)
    correct_count = sum(1 for r in rows if r[3])
    invented_total = sum(r[4] for r in rows)
    decline_rows = [r for r in rows if r[0]["expect"] == "decline"]
    declined_ok = sum(1 for r in decline_rows if r[3])
    answer_rows = [r for r in rows if r[0]["expect"] == "answer"]
    answered_ok = sum(1 for r in answer_rows if r[3])
    seconds = [r[1]["seconds"] for r in rows]
    tokens_in = sum(r[1]["tokens_in"] for r in rows)
    tokens_out = sum(r[1]["tokens_out"] for r in rows)
    called = sum(1 for r in rows if r[1]["tokens_in"] > 0) or 1

    print("\n" + "=" * 60)
    print(f"Correct:              {correct_count} of {total}  (target: at least 17)")
    print(f"Answerable correct:   {answered_ok} of {len(answer_rows)}")
    print(f"Declines correct:     {declined_ok} of {len(decline_rows)}  (target: all)")
    print(f"Invented citations:   {invented_total}  (target: 0)")
    print(f"Average time:         {sum(seconds) / total:.1f}s, slowest {max(seconds):.1f}s  (target: under 10s)")
    print(f"Tokens:               {tokens_in} in, {tokens_out} out across {called} Claude calls")

    lines = [
        "# RAG test results",
        "",
        f"Run on {date.today().isoformat()}. Every question uses the made-up release policy.",
        "",
        f"- Index: `{config['collection_name']}-v{config['version']}`, embedding model `{config['embedding_model']}`, "
        f"split on `{config['split_on']}`, `min_score` {config['min_score']}",
        f"- Answer model: `{answer.MODEL}`",
        "",
        "## Summary",
        "",
        "| Measure | Result | Target |",
        "|---|---|---|",
        f"| Correct overall | {correct_count} of {total} | at least 17 of 20 |",
        f"| Answerable questions correct | {answered_ok} of {len(answer_rows)} | |",
        f"| Questions with no answer declined | {declined_ok} of {len(decline_rows)} | all |",
        f"| Invented citations | {invented_total} | 0 |",
        f"| Average time per question | {sum(seconds) / total:.1f} s (slowest {max(seconds):.1f} s) | under 10 s |",
        f"| Tokens | {tokens_in} in, {tokens_out} out across {called} Claude calls | |",
        "",
        "## Each question",
        "",
        "| # | Type | Question | Result | Correct | Retrieved sections | Cited | Notes |",
        "|---|---|---|---|---|---|---|---|",
    ]
    for case, result, status, correct, invented, reasons in rows:
        retrieved = ", ".join(str(section_number(h)) for h in result["retrieved"]) or "none"
        cited = ", ".join(str(section_number(h)) for h in result["citations"]) or "none"
        note = "; ".join(reasons) if reasons else ""
        lines.append(
            f"| {case['id']} | {case['type']} | {case['question']} | {status} | {'yes' if correct else 'NO'} "
            f"| {retrieved} | {cited} | {note} |"
        )

    lines += ["", "## Answers given", ""]
    for case, result, status, correct, invented, reasons in rows:
        text = result["answer"] or "(no answer: declined before or without calling Claude)"
        lines.append(f"**{case['id']}. {case['question']}**  ")
        lines.append(f"{text}")
        lines.append("")

    lines += [
        "## How to read this",
        "",
        "- A failure marked *keyword check only* may be a wording difference, not a wrong answer. Read the answer before logging it as a failure.",
        "- Scores come from one run. Re-run after any change to the policy, `chunking.yaml`, the prompt or the models.",
        "",
    ]
    RESULTS_FILE.write_text("\n".join(lines), encoding="utf-8")
    print(f"\nResults saved to {RESULTS_FILE}")


if __name__ == "__main__":
    main()
