# NetSuite AI Connector: audit-trail checklist (Agents Finance template)

Based on Oracle NetSuite documentation read on 3 December 2026. Tick each item in a sandbox first.

## Once, at set-up
- [ ] List every integration record with the NetSuite AI Connector Service scope (Setup > Integration > Manage Integrations). Disable any you do not recognise.
- [ ] Write the policy file: who may use the connector, under which role, and which AI clients are allowed.
- [ ] Keep the Administrator role out of MCP. Give each AI-enabled user a dedicated role.
- [ ] Employee Center: only if needed, set MCP Server Connection, Log in using OAuth 2.0 Access Tokens and REST Web Services to Full on a customised Employee Center role (all three default to None).
- [ ] In a sandbox, make one change with each tool you plan to allow and open System Notes on the record: check that AI Used shows the client string. Note any tool whose change leaves AI Used empty.
- [ ] Copy the exact client strings into allowed_client_patterns.
- [ ] Decide the capture day. Production keeps 21 days of Execution Log data; sandbox keeps 7.

## Every week
- [ ] Capture Execution Log > AI Connector Service (MCP) for each integration record and save it as exec-log-YYYY-MM-DD.csv.
- [ ] Export the System Notes rows for the week (records the agents touch), including the AI Used column.
- [ ] Run netsuite_ai_audit.py and file the report with the capture.
- [ ] For every HIGH: find the approver, or reverse the change and raise an incident.
- [ ] For every MEDIUM: write one line of explanation in the report.
- [ ] Sign and date the report.

## Every month, before close
- [ ] Check that no two captures are more than 20 days apart (production).
- [ ] Re-read the role permissions of every AI-enabled user and compare with the policy file.
- [ ] Remove users and integration records that are no longer needed.
