"""run_tests.py: run the readiness checker on every test case and score it.

Each case in tests/expected.json names a submission file and the result we
expect for each rule. This script runs the checker on every case, compares
the real result to the expected one, and reports accuracy, tokens and time.

Usage:
  python run_tests.py
"""
import json
import time
from datetime import date
from pathlib import Path

import anthropic
from dotenv import load_dotenv

import check

CASES_FILE = Path("tests/expected.json")
RESULTS_FILE = Path("tests/results.md")


def run_case(client, rules, case):
    """Run the checker on one case and return the checked findings, token usage and seconds."""
    submission = Path(case["file"]).read_text(encoding="utf-8")
    start = time.time()
    text, usage = check.ask_claude(client, rules, submission)
    seconds = time.time() - start
    try:
        findings = check.parse_findings(text)
        checked = check.verify(findings, rules, submission)
    except (ValueError, KeyError, json.JSONDecodeError):
        checked = {
            rule_id: {"status": "ERROR", "evidence": "", "reason": "Could not read the answer.", "note": ""}
            for rule_id in rules
        }
    return checked, usage, seconds


def expected_decision(expected):
    return "READY" if all(status == "PASS" for status in expected.values()) else "NOT READY"


def main():
    load_dotenv()
    client = anthropic.Anthropic()
    rules = check.load_rules()
    cases = json.loads(CASES_FILE.read_text(encoding="utf-8"))

    rule_total = rule_correct = decision_correct = review_count = 0
    tokens_in = tokens_out = 0
    seconds_list = []
    rows = []
    problems = []

    print(f"Running {len(cases)} test cases...\n")
    for case in cases:
        name = Path(case["file"]).name
        checked, usage, seconds = run_case(client, rules, case)

        wrong = [rid for rid in rules if checked[rid]["status"] != case["expected"][rid]]
        actual = check.decide(checked)
        wanted = expected_decision(case["expected"])

        rule_total += len(rules)
        rule_correct += len(rules) - len(wrong)
        decision_correct += int(actual == wanted)
        review_count += sum(1 for item in checked.values() if item["status"] == "REVIEW")
        tokens_in += usage.input_tokens
        tokens_out += usage.output_tokens
        seconds_list.append(seconds)

        mark = "OK" if actual == wanted and not wrong else "CHECK"
        print(f"{mark:<6}{name:<28} decision: {actual:<10} expected: {wanted:<10} {seconds:.1f}s")
        for rid in wrong:
            item = checked[rid]
            print(f"       {rid}: got {item['status']}, expected {case['expected'][rid]}. {item['reason']}")
            problems.append(f"{name} {rid}: got {item['status']}, expected {case['expected'][rid]}")
        rows.append((name, wanted, actual, ", ".join(wrong) if wrong else "none"))

    average_seconds = sum(seconds_list) / len(seconds_list)
    print("\n" + "=" * 60)
    print(f"Decisions correct:   {decision_correct} of {len(cases)}")
    print(f"Rule checks correct: {rule_correct} of {rule_total}")
    print(f"Unverified evidence: {review_count} rule results needed review")
    print(f"Average time:        {average_seconds:.1f} seconds per report")
    print(f"Tokens used:         {tokens_in} in, {tokens_out} out ({tokens_in // len(cases)} in and {tokens_out // len(cases)} out per report)")

    lines = [
        "# Test results",
        "",
        f"Run on {date.today().isoformat()} with model `{check.MODEL}`. Every case uses made-up data.",
        "",
        "| Case | Expected | Actual | Rules that differed |",
        "|---|---|---|---|",
    ]
    for name, wanted, actual, wrong in rows:
        lines.append(f"| {name} | {wanted} | {actual} | {wrong} |")
    lines += [
        "",
        f"- Decisions correct: **{decision_correct} of {len(cases)}**",
        f"- Rule checks correct: **{rule_correct} of {rule_total}**",
        f"- Rule results needing review (unverified evidence): {review_count}",
        f"- Average time: {average_seconds:.1f} seconds per report",
        f"- Average tokens: {tokens_in // len(cases)} in and {tokens_out // len(cases)} out per report",
        "",
    ]
    RESULTS_FILE.write_text("\n".join(lines), encoding="utf-8")
    print(f"\nResults saved to {RESULTS_FILE}")


if __name__ == "__main__":
    main()
