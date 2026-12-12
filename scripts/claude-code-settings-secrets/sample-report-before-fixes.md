# Claude Code settings secret audit

Verdict: **NO-GO: fix HIGH findings before you push, share or build**  
HIGH 8 · MEDIUM 2 · INFO 0

| Severity | Repo | File | Check | Detail | Fix |
|---|---|---|---|---|---|
| HIGH | month-end-scripts | .claude/settings.json | Literal secret: Odoo API key or password in a call | In env.ODOO_API_KEY: 7f3e… (40 chars) — file is TRACKED by git | Rotate the credential at the provider first, then delete the rule (/permissions) and use a $VARIABLE in commands. |
| HIGH | month-end-scripts | .claude/settings.local.json | Literal secret: Xero API call with a literal token | In permissions.allow: eyJh… (67 chars) — file is TRACKED by git | Rotate the credential at the provider first, then delete the rule (/permissions) and use a $VARIABLE in commands. |
| HIGH | month-end-scripts | .claude/settings.local.json | Literal secret: Stripe live secret or restricted key | In permissions.allow: sk_l… (34 chars) — file is TRACKED by git | Rotate the credential at the provider first, then delete the rule (/permissions) and use a $VARIABLE in commands. |
| HIGH | month-end-scripts | .claude/settings.local.json | Literal secret: Holded API key header | In permissions.allow: a1b2… (32 chars) — file is TRACKED by git | Rotate the credential at the provider first, then delete the rule (/permissions) and use a $VARIABLE in commands. |
| HIGH | month-end-scripts | .claude/settings.local.json | Literal secret: VAR=value secret before a command | In permissions.allow: Gl-C… (13 chars) — file is TRACKED by git | Rotate the credential at the provider first, then delete the rule (/permissions) and use a $VARIABLE in commands. |
| HIGH | month-end-scripts | .claude/settings.local.json | settings.local.json is tracked by git | Personal approvals (and any secret in them) go out with every push. | git rm --cached .claude/settings.local.json, add it to .gitignore, rotate whatever it ever held. |
| HIGH | month-end-scripts | .claude/settings.local.json | settings.local.json is in git history | 1 commit(s) touched it; 4 secret-looking value(s) in past versions: Stripe live secret or restricted key sk_l… (34 chars); Xero API call with a literal token eyJh… (67 chars); Holded API key header a1b2… (32 chars); VAR=value secret before a command Gl-C… (13 chars). | Rotate every credential it ever held; history, forks and pushed images keep copies even if you rewrite history. |
| HIGH | month-end-scripts | .dockerignore | Docker build context includes .claude/ | A Dockerfile exists and .dockerignore does not exclude .claude/; COPY . . ships the working tree, ignored files included. | Add  .claude/  (and CLAUDE.md, .mcp.json, .env if they hold secrets) to .dockerignore; rebuild and re-push images. |
| MEDIUM | month-end-scripts | .claude/settings.local.json | Broad allow rule | Bash(curl *) approves any such command, including one written by a prompt injection. | Replace it with a narrow prefix for the exact endpoint, with secrets as $VARIABLES, or move it to ask. |
| MEDIUM | month-end-scripts | .gitignore | Repo .gitignore does not ignore settings.local.json | Only your global git excludes file protects it; a fresh clone, another machine or a colleague can commit it. | Add the line  **/.claude/settings.local.json  to the repository .gitignore and commit it. |

Values are masked (first 4 characters + length). Rotate before you clean up.
