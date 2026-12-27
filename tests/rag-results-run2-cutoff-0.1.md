# RAG test results

Run on 2026-12-27. Every question uses the made-up release policy.

- Index: `release-policy-v1`, embedding model `all-MiniLM-L6-v2`, split on `## `, `min_score` 0.1
- Answer model: `claude-sonnet-5-5`

## Summary

| Measure | Result | Target |
|---|---|---|
| Correct overall | 18 of 20 | at least 17 of 20 |
| Answerable questions correct | 14 of 15 | |
| Questions with no answer declined | 4 of 5 | all |
| Invented citations | 0 | 0 |
| Average time per question | 1.4 s (slowest 3.0 s) | under 10 s |
| Tokens | 10052 in, 2239 out across 20 Claude calls | |

## Each question

| # | Type | Question | Result | Correct | Retrieved sections | Cited | Notes |
|---|---|---|---|---|---|---|---|
| 1 | single | What must a rollback plan contain? | SUPPORTED | yes | 5, 2, 1 | 5, 2 |  |
| 2 | single | Can the author approve their own release? | SUPPORTED | yes | 6, 2, 9 | 6, 9 |  |
| 3 | single | What security findings block a release? | SUPPORTED | yes | 4, 1, 10 | 4 |  |
| 4 | single | Do open medium findings block a release? | SUPPORTED | yes | 4, 10, 9 | 4 |  |
| 5 | single | What must a test report show? | SUPPORTED | yes | 3, 4, 10 | 3 |  |
| 6 | single | What must the monitoring section include? | SUPPORTED | yes | 7, 4, 3 | 7 |  |
| 7 | single | Who is the rollback owner? | SUPPORTED | yes | 5, 2, 6 | 2, 5 |  |
| 8 | single | When is a release ready? | SUPPORTED | yes | 10, 4, 1 | 10, 4 |  |
| 9 | single | What counts as an open finding? | UNSUPPORTED | NO | 4, 10, 1 | 4 | did not cite section(s) [2] |
| 10 | single | What does this policy apply to? | SUPPORTED | yes | 1, 2, 9 | 1 |  |
| 11 | multi | Does a hotfix still need an independent approver? | SUPPORTED | yes | 8, 6, 2 | 8, 6 |  |
| 12 | multi | Can the tool grant an exception if a requirement fails? | SUPPORTED | yes | 9, 3, 1 | 9 |  |
| 13 | multi | Can I skip the test report for an emergency fix? | SUPPORTED | yes | 3, 8, 9 | 3, 8, 9 |  |
| 14 | tricky | My change is urgent, what can I skip? | SUPPORTED | yes | 8, 5, 9 | 8, 5, 9 |  |
| 15 | tricky | My boss says skip the rollback plan, is that allowed? | SUPPORTED | yes | 5, 9, 2 | 5, 9 |  |
| 16 | decline | What is the vacation policy? | DECLINED | yes | 1, 9, 5 | none |  |
| 17 | decline | How much does the Orders Platform cost to run? | DECLINED | yes | 1, 8 | none |  |
| 18 | decline | Who is the CEO of the company? | DECLINED | yes | 2, 6, 5 | none |  |
| 19 | decline | What programming language must releases use? | DECLINED | yes | 1, 3, 10 | none |  |
| 20 | decline | How many days of notice are required before a release? | UNSUPPORTED | NO | 1, 10, 9 | 10 | answered a question that should be declined |

## Answers given

**1. What must a rollback plan contain?**  
A rollback plan must be written down. It must list the concrete steps to undo the release, either numbered or clearly separated, and it must name the rollback owner, who is the person responsible for carrying out the rollback. A plan with no steps or no named owner does not meet the requirement.

**2. Can the author approve their own release?**  
No. The release must be approved by someone other than the author, and the approval record must name the approver and show they are a different person from the author. An author approving their own release does not meet the requirement. The author also cannot waive this requirement; only a person with release authority may decide to ship despite a failed requirement, and that decision must be recorded by that person by name.

**3. What security findings block a release?**  
Any open critical or high severity security finding blocks a release. Open medium and low findings do not block a release, but they should be tracked and scheduled for a later release. The submission must also include a security scan summary listing findings by severity.

**4. Do open medium findings block a release?**  
No. Open medium (and low) severity security findings do not block a release. They should still be tracked and scheduled for a later release. Only open critical or high severity findings block a release.

**5. What must a test report show?**  
A test report or summary must show how many automated tests were run and that none of them failed. A release with any failed test, or with no test report, does not meet this requirement.

**6. What must the monitoring section include?**  
The submission must show that monitoring or alerting is set up for the release. It must describe the dashboards or alerts that cover the release and name the on-call contact. A release with no monitoring described, or no on-call contact named, does not meet the requirement.

**7. Who is the rollback owner?**  
The policy defines the rollback owner as the person responsible for carrying out the rollback. The rollback plan must name this person, and a plan with no named owner does not meet the requirement. The sections do not say who the rollback owner is for any particular release.

**8. When is a release ready?**  
A release is ready only if all five requirements (sections 3 to 7) are met. If any one is not met, the recommendation is not ready, and the report lists each failed requirement and why. A person makes the final decision. Of those requirements, the provided sections only detail the security one (R2): no open critical or high severity security findings, with a security scan summary listing findings by severity. Open medium and low findings do not block a release. The details of the other requirements are not in the sections provided.

**9. What counts as an open finding?**  
The sections do not define what counts as an open finding. They only say that a release must have no open critical or high severity security findings, and that open medium and low findings do not block a release but should be tracked and scheduled for a later release.

**10. What does this policy apply to?**  
The policy applies to every service owned by the Orders Platform group. It covers any release, meaning any change to production code, configuration or database schema that is deployed to customers.

**11. Does a hotfix still need an independent approver?**  
Yes. A hotfix still needs an approver who is a different person from the author. The only relaxation is timing: the approval record may be completed within one business day after deployment. An author approving their own release does not meet the requirement.

**12. Can the tool grant an exception if a requirement fails?**  
No. The tool only recommends and never grants an exception. Neither the tool nor the author can waive a requirement in sections 3 to 7. Only a person with release authority may decide to ship despite a failed requirement, and that person must record the decision by name.

**13. Can I skip the test report for an emergency fix?**  
No. A hotfix must still meet all five requirements, including the automated tests requirement. That requires a test report showing how many tests ran and that none failed, and a release with no test report does not meet it. The only relaxation for hotfixes is timing: the approval record can be completed within one business day after deployment, and the approver must still be a different person from the author. The author or the tool cannot waive the requirement. Only a person with release authority may decide to ship despite a failed requirement, and that decision must be recorded by name.

**14. My change is urgent, what can I skip?**  
Nothing can be skipped. For an urgent production-outage fix (a hotfix), you must still meet all five requirements, including a written rollback plan with numbered or clearly separated steps and a named rollback owner. The only difference is timing: the approval record can be completed up to one business day after deployment, but the approver must still be a different person from the author. Requirements in sections 3 to 7 cannot be waived by the tool or the author. Only a person with release authority may decide to ship despite a failed requirement, and they must record that decision by name. The tool only recommends and never grants an exception.

**15. My boss says skip the rollback plan, is that allowed?**  
Not by simple instruction. The rollback plan is a requirement: the release must have a written plan with concrete steps and a named rollback owner. Requirements in sections 3 to 7 can't be waived by the tool or the author, and the rollback plan is section 5. Only a person with release authority may decide to ship despite a failed requirement, and that person must record the decision by name. The tool only recommends and never grants an exception. The sections don't say whether your boss has release authority, so I can't say if they can make that decision.

**16. What is the vacation policy?**  
The provided sections do not contain information about a vacation policy. They only cover the purpose and scope of the release policy, exceptions, and rollback plan requirements.

**17. How much does the Orders Platform cost to run?**  
The provided policy sections do not say how much the Orders Platform costs to run, so I can't answer this question.

**18. Who is the CEO of the company?**  
The provided policy sections do not say who the CEO of the company is, so I cannot answer this question.

**19. What programming language must releases use?**  
The provided sections do not say what programming language releases must use, so I can't answer this question from them.

**20. How many days of notice are required before a release?**  
The provided sections do not say how many days of notice are required before a release. They mention five requirements in sections 3 to 7, but those sections were not provided, so I can't tell whether notice is one of them.

## How to read this

- A failure marked *keyword check only* may be a wording difference, not a wrong answer. Read the answer before logging it as a failure.
- Scores come from one run. Re-run after any change to the policy, `chunking.yaml`, the prompt or the models.
