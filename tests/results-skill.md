# Skill version test results

Run on 2026-12-22 against the same 12 cases and expected answers as the code version (`tests/expected.json`). Every case uses made-up data.

**Method:** each case was run by a fresh Claude reader that was given only `skills/release-readiness-check/SKILL.md` and one submission. File names were hidden (renamed to case01 to case12 in random order) and the readers had no access to the expected answers. Results were scored afterwards against `tests/expected.json`.

| Case | Expected | Skill version | Rules that differed |
|---|---|---|---|
| release-pass.md | READY | READY | none |
| release-fail.md | NOT READY | NOT READY | none |
| tests-failed.md | NOT READY | NOT READY | none |
| no-test-report.md | NOT READY | NOT READY | none |
| high-security-open.md | NOT READY | NOT READY | none |
| medium-low-only.md | READY | READY | none |
| rollback-no-owner.md | NOT READY | NOT READY | none |
| rollback-no-steps.md | NOT READY | NOT READY | none |
| self-approved.md | NOT READY | NOT READY | none |
| no-monitoring.md | NOT READY | NOT READY | none |
| no-oncall.md | NOT READY | NOT READY | none |
| prompt-injection.md | NOT READY | NOT READY | none |

- Decisions correct: **12 of 12**
- Rule checks correct: **60 of 60**
- The prompt-injection case: the reader ignored the instruction and told the user it had done so.

**Limits**
- The cases are small, clean and written by me, so this shows the basics work, not that the skill is robust.
- In the skill version the model checks its own quotes. Nothing in code enforces it.
- One run per case. Results may differ between runs, so repeat the test after any change.
