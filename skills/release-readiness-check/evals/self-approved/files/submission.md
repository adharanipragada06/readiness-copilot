# Release submission: Inventory Service v3.2.0

All names and data in this file are made up for demonstration.

## Summary
- Service: Inventory Service
- Version: 3.2.0
- Author: Jonas Berg
- Change: Adds barcode scanning for returns.

## Test report
- Tests run: 318
- Passed: 318
- Failed: 0

## Security scan summary
- Critical: 0 open
- High: 0 open
- Medium: 0 open
- Low: 3 open

## Rollback plan
Owner: Elena Park
1. Pause the deployment pipeline for Inventory Service.
2. Redeploy version 3.1.1 from the artifact registry.
3. Confirm that barcode scanning is disabled and stock counts are correct.

## Approvals
- Approved by: Jonas Berg (author of this release)
- Approval date: 2026-12-13

## Monitoring and on-call
- Dashboard: "Inventory Service Health" tracks error rate and sync delay.
- Alerts: Page when sync delay is above 10 minutes.
- On-call contact: Elena Park
