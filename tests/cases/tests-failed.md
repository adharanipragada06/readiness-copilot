# Release submission: Orders Service v2.5.1

All names and data in this file are made up for demonstration.

## Summary
- Service: Orders Service
- Version: 2.5.1
- Author: Dana Whitfield
- Change: Improves tax rounding on split shipments.

## Test report
- Tests run: 418
- Passed: 415
- Failed: 3 (checkout_split_shipment, tax_rounding, refund_partial)

## Security scan summary
- Critical: 0 open
- High: 0 open
- Medium: 2 open
- Low: 5 open

## Rollback plan
Owner: Marcus Lee
1. Pause the deployment pipeline for Orders Service.
2. Redeploy version 2.4.0 from the artifact registry.
3. Run the database migration revert script `revert_2_5_1.sql`.
4. Confirm that the health check returns OK.

## Approvals
- Approved by: Priya Raman (Engineering Manager)
- Approval date: 2026-12-12

## Monitoring and on-call
- Dashboard: "Orders Service Health" tracks error rate, latency and order volume.
- Alerts: Page when the error rate is above 2 percent for 5 minutes.
- On-call contact: Marcus Lee
