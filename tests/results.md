# Test results

Run on 2026-12-20 with model `claude-sonnet-5-5`. Every case uses made-up data.

| Case | Expected | Actual | Rules that differed |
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
- Rule results needing review (unverified evidence): 0
- Average time: 2.8 seconds per report
- Average tokens: 1429 in and 387 out per report
