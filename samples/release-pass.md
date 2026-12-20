# Release submission: Orders Service v2.4.0

All names and data in this file are made up for demonstration.

## Summary
- Service: Orders Service
- Version: 2.4.0
- Author: Dana Whitfield
- Change: Adds support for split shipments on a single order.

## Test report
- Tests run: 418
- Passed: 418
- Failed: 0

## Security scan summary
- Critical: 0 open
- High: 0 open
- Medium: 2 open (tracked, scheduled for the next release)
- Low: 5 open

## Rollback plan
Owner: Marcus Lee
1. Pause the deployment pipeline for Orders Service.
2. Redeploy version 2.3.7 from the artifact registry.
3. Run the database migration revert script `revert_2_4_0.sql`.
4. Confirm that the health check returns OK and post the result in the release channel.

## Approvals
- Approved by: Priya Raman (Engineering Manager)
- Approval date: 2026-12-10

## Monitoring and on-call
- Dashboard: "Orders Service Health" tracks error rate, latency and order volume.
- Alerts: Page when the error rate is above 2 percent for 5 minutes.
- On-call contact: Marcus Lee
