# Readiness: NO-GO

Environment: CONTOSO-UAT (fictitious)  |  checked: 2026-11-30
HIGH: 3  MEDIUM: 4  INFO: 4

- [HIGH] ROLES: Extra powerful role on the agent identity: System administrator.
- [HIGH] RETENTION: Agent activity is kept 90 days but your close evidence needs 400: export it or change the system job.
- [HIGH] UAT: T09 is a must-pass test and was not run.
- [MEDIUM] PUBLISH: Agent not confirmed as shared with the organization.
- [MEDIUM] SCOPE: 2 modules in a pilot that allows 1.
- [MEDIUM] ALERTS: 'Notify if a run is skipped due to limit' not enabled.
- [MEDIUM] UAT: T08 failed: Message did not say how many rows were skipped (fictitious)
- [INFO] CREDITS: Estimated 840 credits/month (rate 2 per exception, source: proMX article of 11 Nov 2026, not on Microsoft Learn: confirm in Microsoft's agent usage estimator).
- [INFO] LIMIT: Monthly limit 300 is below the 420 expected exceptions: the agent will skip runs once it reaches the limit.
- [INFO] UAT: T12 not run.
- [INFO] UAT: T14 not run.
