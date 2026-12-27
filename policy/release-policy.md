# Orders Platform Release Policy

All names and content in this document are made up for demonstration.

## 1. Purpose and scope

This policy sets the conditions a software release must meet before it goes to production. It applies to every service owned by the Orders Platform group. A release is any change to production code, configuration or database schema that is deployed to customers.

## 2. Definitions

- **Author:** the person who prepared the release and is named in the submission.
- **Approver:** a person who reviews the release submission and records approval.
- **Open finding:** a security finding that has not been fixed or formally closed.
- **Rollback owner:** the person responsible for carrying out the rollback.
- **On-call contact:** the person responsible for responding to problems after the release.

## 3. Automated tests (R1)

Every automated test for the release must pass. The submission must include a test report or summary that shows how many tests were run and that none failed. A release with any failed test, or with no test report, does not meet this requirement.

## 4. Security findings (R2)

The release must have no open critical or high severity security findings. The submission must include a security scan summary that lists findings by severity. Open medium and low findings do not block a release, but they should be tracked and scheduled for a later release.

## 5. Rollback plan (R3)

The release must have a written rollback plan. The plan must list the concrete steps to undo the release, numbered or clearly separated, and must name the rollback owner. A plan with no steps, or with no named owner, does not meet this requirement.

## 6. Independent approval (R4)

Someone other than the author must approve the release. The approval record must name the approver and show that the approver is a different person from the author. An author approving their own release does not meet this requirement.

## 7. Monitoring and on-call (R5)

Monitoring or alerting must be set up for the release. The submission must describe the dashboards or alerts that cover the release and must name the on-call contact. A release with no monitoring described, or no on-call contact named, does not meet this requirement.

## 8. Emergency hotfixes

A hotfix is an urgent release that fixes a production outage. Hotfixes follow all five requirements above. The only difference is timing: the approval record may be completed within one business day after deployment, but the approver must still be a different person from the author.

## 9. Exceptions

No requirement in sections 3 to 7 may be waived by the tool or by the author. A person with release authority may decide to ship despite a failed requirement, and that decision must be recorded by that person by name. The tool only recommends. It never grants an exception.

## 10. Decision rule

A release is ready only if all five requirements (sections 3 to 7) are met. If any one is not met, the recommendation is not ready, and the report lists each requirement that failed and why. A person makes the final decision.