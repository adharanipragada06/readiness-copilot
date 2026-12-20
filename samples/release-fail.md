# Release submission: Billing Service v1.9.0

All names and data in this file are made up for demonstration.

## Summary
- Service: Billing Service
- Version: 1.9.0
- Author: Tomas Herrera
- Change: Adds annual billing plans and prorated upgrades.

## Test report
- Tests run: 276
- Passed: 276
- Failed: 0

## Security scan summary
- Critical: 0 open
- High: 1 open (SQL injection risk in the invoice search endpoint, ticket SEC-481)
- Medium: 3 open
- Low: 4 open

## Rollback plan
1. Redeploy version 1.8.4 from the artifact registry.
2. Revert the invoice schema migration.
3. Confirm that invoices generate correctly.

## Approvals
- Approved by: Tomas Herrera
- Approval date: 2026-12-11

## Monitoring and on-call
- Dashboard: "Billing Service Health" tracks error rate and invoice volume.
- Alerts: Page when the error rate is above 2 percent for 5 minutes.
- On-call contact: Marcus Lee
