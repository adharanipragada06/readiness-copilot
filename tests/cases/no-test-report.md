# Release submission: Orders Service v2.5.2

All names and data in this file are made up for demonstration.

## Summary
- Service: Orders Service
- Version: 2.5.2
- Author: Dana Whitfield
- Change: Adds a new field for delivery instructions.

## Security scan summary
- Critical: 0 open
- High: 0 open
- Medium: 1 open
- Low: 3 open

## Rollback plan
Owner: Marcus Lee
1. Pause the deployment pipeline for Orders Service.
2. Redeploy version 2.5.1 from the artifact registry.
3. Confirm that the health check returns OK.

## Approvals
- Approved by: Priya Raman (Engineering Manager)
- Approval date: 2026-12-13

## Monitoring and on-call
- Dashboard: "Orders Service Health" tracks error rate, latency and order volume.
- Alerts: Page when the error rate is above 2 percent for 5 minutes.
- On-call contact: Marcus Lee
