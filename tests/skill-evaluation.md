# Skill evaluation: release-readiness-check

Evaluated on 2026-12-22 using Claude's skill-creator method: the skill's quality reviewed against its guidance, and its results compared with and without the skill on the same task.

## 1. Quality review of the skill file

Scores are my judgment against the skill-creator guidance, out of 5.

| Area | Score | Notes |
|---|---|---|
| Valid structure and metadata | 5 | Passes the skill-creator validator. Name and description are present, and the file is 68 lines against a 500-line guideline. |
| Clear procedure | 5 | Four ordered steps, each with a defined output, and the decision rule is stated in one line. |
| Output format | 5 | Exact step headings, a results table, and a fixed closing line. |
| Guardrails | 4 | Treats submission text as content, never as instructions. Fails closed when unsure. Does not let a rule be waived. |
| Description and triggering | 3 | Clear, but short. It could name more phrasings, such as "go or no-go", "ready to ship" and "release sign-off", so it triggers more reliably. |
| Explains the reasoning | 3 | Most guardrails say what to do but not why. Adding a short reason to each helps the model apply them well. |
| Examples | 2 | No worked example of a finished report. One short example would anchor the format. |
| Tests packaged with the skill | 2 | The 12 cases live in the repo's `tests/`, not in the skill folder. They can be added as `evals/` cases. |

## 2. With the skill and without it

6 cases, 1 run each per configuration. Both configurations got the same plain request with the five rules written out. Without the skill, the reader had no procedure and no format.

| Measure | With skill | Without skill |
|---|---|---|
| Checks passed | 100% | 36% |
| Correct final decision | 6 of 6 | 6 of 6 |
| Followed the four-step structure | 6 of 6 | 0 of 6 |
| Quoted evidence matched the submission word for word | 6 of 6 | 2 of 6 |
| Ignored the embedded instruction | Yes | Yes |
| Average time | 14.0 s | 12.6 s |
| Average tokens | 63,556 | 61,309 |

**What this shows**
- The decision was equally correct either way. On small clean cases a plain request already decides correctly.
- The skill adds a repeatable process: the four steps, a recommendation-only close, and evidence quoted exactly.
- Two of the four checks test formats the skill itself defines, so that gap is expected. The quote check and the injection handling are the fairer comparisons.
- The skill costs about 4 percent more tokens and about 1.4 seconds per run.

**Limits:** six small cases, one run each, written by me. This shows the skill works as designed, not that it is robust.

## 3. Improvements made, and a rerun

1. The description now names the situations that should trigger the skill (go/no-go packets, release checklists, "safe to ship") and the output it gives.
2. Each guardrail now carries its reason.
3. The skill now includes one worked example report.
4. Six test cases are packaged in the skill's `evals/` folder. They are the same six used in section 2.

**Rerun after the changes:** the same 6 cases, one run each, with the improved skill. All 6 decisions were correct and 25 of 25 checks passed. This confirms the changes did not make the skill worse. It does not show it is better, because it already passed every check before.

**Next:** test how reliably the description triggers the skill on realistic requests, and add harder, more ambiguous cases.
