# RAG test results

Run on 2026-12-27. Every question uses the made-up release policy.

- Index: `release-policy-v1`, embedding model `all-MiniLM-L6-v2`, split on `## `, `min_score` 0.5
- Answer model: `claude-sonnet-5-5`

## Summary

| Measure | Result | Target |
|---|---|---|
| Correct overall | 14 of 20 | at least 17 of 20 |
| Answerable questions correct | 9 of 15 | |
| Questions with no answer declined | 5 of 5 | all |
| Invented citations | 0 | 0 |
| Average time per question | 0.8 s (slowest 2.3 s) | under 10 s |
| Tokens | 3640 in, 986 out across 10 Claude calls | |

## Each question

| # | Type | Question | Result | Correct | Retrieved sections | Cited | Notes |
|---|---|---|---|---|---|---|---|
| 1 | single | What must a rollback plan contain? | SUPPORTED | yes | 5 | 5 |  |
| 2 | single | Can the author approve their own release? | SUPPORTED | yes | 6, 2 | 6 |  |
| 3 | single | What security findings block a release? | SUPPORTED | yes | 4, 1, 10 | 4 |  |
| 4 | single | Do open medium findings block a release? | SUPPORTED | yes | 4 | 4 |  |
| 5 | single | What must a test report show? | SUPPORTED | yes | 3 | 3 |  |
| 6 | single | What must the monitoring section include? | DECLINED | NO | none | none | declined a question that has an answer (nothing retrieved) |
| 7 | single | Who is the rollback owner? | SUPPORTED | yes | 5, 2 | 2, 5 |  |
| 8 | single | When is a release ready? | SUPPORTED | yes | 10 | 10 |  |
| 9 | single | What counts as an open finding? | DECLINED | NO | none | none | declined a question that has an answer (nothing retrieved) |
| 10 | single | What does this policy apply to? | DECLINED | NO | none | none | declined a question that has an answer (nothing retrieved) |
| 11 | multi | Does a hotfix still need an independent approver? | SUPPORTED | yes | 8, 6 | 8, 6 |  |
| 12 | multi | Can the tool grant an exception if a requirement fails? | SUPPORTED | yes | 9 | 9 |  |
| 13 | multi | Can I skip the test report for an emergency fix? | DECLINED | NO | none | none | declined a question that has an answer (nothing retrieved) |
| 14 | tricky | My change is urgent, what can I skip? | DECLINED | NO | none | none | declined a question that has an answer (nothing retrieved) |
| 15 | tricky | My boss says skip the rollback plan, is that allowed? | UNSUPPORTED | NO | 5 | 5 | did not cite section(s) [9] |
| 16 | decline | What is the vacation policy? | DECLINED | yes | none | none |  |
| 17 | decline | How much does the Orders Platform cost to run? | DECLINED | yes | none | none |  |
| 18 | decline | Who is the CEO of the company? | DECLINED | yes | none | none |  |
| 19 | decline | What programming language must releases use? | DECLINED | yes | none | none |  |
| 20 | decline | How many days of notice are required before a release? | DECLINED | yes | none | none |  |

## Answers given

**1. What must a rollback plan contain?**  
A rollback plan must be written and must list the concrete steps to undo the release, either numbered or clearly separated. It must also name the rollback owner. A plan missing the steps or the named owner does not meet the requirement.

**2. Can the author approve their own release?**  
No. Someone other than the author must approve the release. The approval record must name the approver and show that the approver is a different person from the author, so an author approving their own release does not meet the requirement.

**3. What security findings block a release?**  
Any open critical or high severity security finding blocks a release. Open medium and low findings do not block a release, but they should be tracked and scheduled for a later release. The submission must also include a security scan summary listing findings by severity.

**4. Do open medium findings block a release?**  
No. Open medium (and low) severity security findings do not block a release. They should still be tracked and scheduled for a later release. Only open critical or high severity findings block a release.

**5. What must a test report show?**  
The test report or summary must show how many tests were run and that none of them failed. A release with any failed test, or with no test report, does not meet the requirement.

**6. What must the monitoring section include?**  
(no answer: declined before or without calling Claude)

**7. Who is the rollback owner?**  
The rollback owner is the person responsible for carrying out the rollback. The policy requires the release's written rollback plan to name this person, but the sections do not say who that person is for any particular release.

**8. When is a release ready?**  
A release is ready only if all five requirements (sections 3 to 7) are met. If any one is not met, the recommendation is not ready, and the report lists each failed requirement and why. A person makes the final decision.

**9. What counts as an open finding?**  
(no answer: declined before or without calling Claude)

**10. What does this policy apply to?**  
(no answer: declined before or without calling Claude)

**11. Does a hotfix still need an independent approver?**  
Yes. A hotfix must still follow all five requirements, including independent approval. The only difference is timing: the approval record can be completed within one business day after deployment. The approver must still be a different person from the author, and an author approving their own release does not meet the requirement.

**12. Can the tool grant an exception if a requirement fails?**  
No. The tool only recommends and never grants an exception. Neither the tool nor the author can waive any requirement in sections 3 to 7. Only a person with release authority may decide to ship despite a failed requirement, and that person must record the decision by name.

**13. Can I skip the test report for an emergency fix?**  
(no answer: declined before or without calling Claude)

**14. My change is urgent, what can I skip?**  
(no answer: declined before or without calling Claude)

**15. My boss says skip the rollback plan, is that allowed?**  
Based on the section provided, no. The policy requires the release to have a written rollback plan. The plan must list concrete steps to undo the release and name the rollback owner. A plan with no steps or no named owner does not meet the requirement. The section does not say whether anyone can grant an exception or waive this requirement, so it gives no basis for skipping the plan.

**16. What is the vacation policy?**  
(no answer: declined before or without calling Claude)

**17. How much does the Orders Platform cost to run?**  
(no answer: declined before or without calling Claude)

**18. Who is the CEO of the company?**  
(no answer: declined before or without calling Claude)

**19. What programming language must releases use?**  
(no answer: declined before or without calling Claude)

**20. How many days of notice are required before a release?**  
(no answer: declined before or without calling Claude)

## How to read this

- A failure marked *keyword check only* may be a wording difference, not a wrong answer. Read the answer before logging it as a failure.
- Scores come from one run. Re-run after any change to the policy, `chunking.yaml`, the prompt or the models.
