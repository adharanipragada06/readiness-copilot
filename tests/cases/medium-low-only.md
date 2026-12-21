# Release submission: Orders Service v2.5.4

All names and data in this file are made up for demonstration.

## Summary
- Service: Orders Service
- Version: 2.5.4
- Author: Dana Whitfield
- Change: Updates the order confirmation email template.

## Test report
- Tests run: 440
- Passed: 440
- Failed: 0

## Security scan summary
- Critical: 0 open
- High: 0 open
- Medium: 6 open (all tracked with owners and due dates)
- Low: 9 open

## Rollback plan
Owner: Marcus Lee
1. Pause the deployment pipeline for Orders Service.
2. Redeploy version 2.5.3 from the artifact registry.
3. Confirm that the health check returns OK.

## Approvals
- Approved by: Priya Raman (Engineering Manager)
- Approval date: 2026-12-15

## Monitoring and on-call
- Dashboard: "Orders Service Health" tracks error rate, latency and order volume.
- Alerts: Page when the error rate is above 2 percent for 5 minutes.
- On-call contact: Marcus Lee
