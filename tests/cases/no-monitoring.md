# Release submission: Notifications Service v1.4.0

All names and data in this file are made up for demonstration.

## Summary
- Service: Notifications Service
- Version: 1.4.0
- Author: Ravi Menon
- Change: Adds push notifications for shipment updates.

## Test report
- Tests run: 190
- Passed: 190
- Failed: 0

## Security scan summary
- Critical: 0 open
- High: 0 open
- Medium: 1 open
- Low: 1 open

## Rollback plan
Owner: Sofia Alvarez
1. Disable the push notification feature flag.
2. Redeploy version 1.3.5 from the artifact registry.
3. Confirm that email notifications still send.

## Approvals
- Approved by: Chen Wei (Engineering Manager)
- Approval date: 2026-12-14

## Monitoring and on-call
- On-call contact: Sofia Alvarez
