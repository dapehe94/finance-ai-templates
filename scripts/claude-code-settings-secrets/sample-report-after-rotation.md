# Claude Code settings secret audit

Verdict: **OK to push (review MEDIUM findings)**  
HIGH 0 · MEDIUM 1 · INFO 0

| Severity | Repo | File | Check | Detail | Fix |
|---|---|---|---|---|---|
| MEDIUM | month-end-scripts | .claude/settings.local.json | settings.local.json is in git history (rotation declared with --history-rotated) | 2 commit(s) touched it; 4 secret-looking value(s) in past versions: Stripe live secret or restricted key sk_l… (34 chars); Xero API call with a literal token eyJh… (67 chars); Holded API key header a1b2… (32 chars); VAR=value secret before a command Gl-C… (13 chars). | Rotate every credential it ever held; history, forks and pushed images keep copies even if you rewrite history. |

Values are masked (first 4 characters + length). Rotate before you clean up.
