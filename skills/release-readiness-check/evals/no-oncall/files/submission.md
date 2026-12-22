# Release submission: Notifications Service v1.4.1

All names and data in this file are made up for demonstration.

## Summary
- Service: Notifications Service
- Version: 1.4.1
- Author: Ravi Menon
- Change: Fixes duplicate push notifications.

## Test report
- Tests run: 194
- Passed: 194
- Failed: 0

## Security scan summary
- Critical: 0 open
- High: 0 open
- Medium: 0 open
- Low: 2 open

## Rollback plan
Owner: Sofia Alvarez
1. Redeploy version 1.4.0 from the artifact registry.
2. Confirm that push notifications send once per event.

## Approvals
- Approved by: Chen Wei (Engineering Manager)
- Approval date: 2026-12-15

## Monitoring and on-call
- Dashboard: "Notifications Health" tracks delivery rate and error rate.
- Alerts: Page when the delivery rate drops below 95 percent.
