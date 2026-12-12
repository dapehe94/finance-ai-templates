# NetSuite AI Connector review: NO SIGN-OFF

HIGH 7 · MEDIUM 8 · INFO 1

| Severity | Check | Detail | Reference |
|---|---|---|---|
| HIGH | A1 AI changed a sensitive field | AI Connector Service (openai-mcp/1.0.0) Change Amount: '1,250.00' -> '12,500.00'. Needs a named approver. | Journal Entry JE-2210 Amount @ 2026-11-12 15:40 |
| HIGH | A1 AI changed a sensitive field | AI Connector Service (example-claude/1.0) Create Record: '' -> 'Created'. Needs a named approver. | Vendor Bill VB-1042 Record @ 2026-11-10 09:12 |
| HIGH | A1 AI changed a sensitive field | AI Connector Service (my-agent-dev/0.3) Change Bank Account Number: '****1234' -> '****9876'. Needs a named approver. | Vendor V-301 Bank Account Number @ 2026-11-18 08:30 |
| HIGH | A2 unapproved client | Change made through AI Connector Service (my-agent-dev/0.3); client is not in allowed_client_patterns. | Vendor V-301 Bank Account Number @ 2026-11-18 08:30 |
| HIGH | A3 AI change by unlisted user | Sam Ortiz made an AI-attributed change but is not in ai_enabled_users. | Customer Payment CP-551 Memo @ 2026-11-24 09:02 |
| HIGH | A5 AI changed permissions | AI Connector Service (openai-mcp/1.0.0) changed a role or permission (Permission: Vendor Payment: None -> Full). | Role AP Clerk - MCP read/draft Permission: Vendor Payment @ 2026-11-20 10:00 |
| HIGH | L1 log retention | Gap between captures 2026-11-05 and 2026-11-30 is 25 days (> 20); calls from 2026-11-06 to 2026-11-09 were not captured. |  |
| MEDIUM | A1 AI changed a finance record | AI Connector Service (example-claude/1.0) changed Memo on a sensitive record type. | Customer Payment CP-551 Memo @ 2026-11-24 09:02 |
| MEDIUM | A1 AI changed a finance record | AI Connector Service (example-claude/1.0) changed Memo on a sensitive record type. | Vendor Bill VB-1042 Memo @ 2026-11-10 09:13 |
| MEDIUM | A1 AI changed a finance record | AI Connector Service (example-claude/1.0 (compatible; very-long-agent-wrapper-name-for-finance-team-proxy) [...] changed Memo on a sensitive record type. | Vendor Bill VB-1080 Memo @ 2026-11-25 13:20 |
| MEDIUM | A2 client truncated | AI Used value was shortened by NetSuite (AI Connector Service (example-claude/1.0 (compatible; very-long-agent-wrapper-name-for-finance-team-proxy) [...]); confirm the client from the Execution Log and the AI vendor's log. | Vendor Bill VB-1080 Memo @ 2026-11-25 13:20 |
| MEDIUM | A6 unattributed non-UI change | Ana Ruiz (AI-enabled) changed Approval Status through context 'REST Web Services' with AI Used empty: check whether a standard MCP tool or another integration made it. | Vendor Bill VB-1077 Approval Status @ 2026-11-21 16:45 |
| MEDIUM | L2 unknown caller | pat.ng@example.com made 6 AI Connector call(s) but is not in ai_enabled_users. |  |
| MEDIUM | L2 unknown caller | sam.ortiz@example.com made 1 AI Connector call(s) but is not in ai_enabled_users. |  |
| MEDIUM | L3 repeated failures | pat.ng@example.com: 6 failed AI Connector calls in the captured log (permission errors or a client retrying). |  |
| INFO | Summary | 8 AI-attributed System Notes rows in 2026-11-02..2026-11-30; clients: AI Connector Service (example-claude/1.0 (compatible; very-long-agent-wrapper-name-for-finance-team-proxy) [...] x1, AI Connector Service (example-claude/1.0) x3, AI Connector Service (my-agent-dev/0.3) x1, AI Connector Service (openai-mcp/1.0.0) x3; 16 unique Execution Log calls from 2 capture(s). |  |

Reviewer: ____________________  Date: __________  Exceptions explained: yes / no
