# Release submission: Inventory Service v3.1.0

All names and data in this file are made up for demonstration.

## Summary
- Service: Inventory Service
- Version: 3.1.0
- Author: Jonas Berg
- Change: Adds low-stock alerts for warehouse managers.

## Test report
- Tests run: 302
- Passed: 302
- Failed: 0

## Security scan summary
- Critical: 0 open
- High: 0 open
- Medium: 1 open
- Low: 2 open

## Rollback plan
1. Pause the deployment pipeline for Inventory Service.
2. Redeploy version 3.0.8 from the artifact registry.
3. Run the migration revert script `revert_3_1_0.sql`.
4. Confirm that stock counts match the pre-release snapshot.

## Approvals
- Approved by: Nadia Okafor (Engineering Manager)
- Approval date: 2026-12-11

## Monitoring and on-call
- Dashboard: "Inventory Service Health" tracks error rate and sync delay.
- Alerts: Page when sync delay is above 10 minutes.
- On-call contact: Elena Park
