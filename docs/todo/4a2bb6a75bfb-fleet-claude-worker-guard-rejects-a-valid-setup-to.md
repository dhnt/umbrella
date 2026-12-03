---
id: 4a2bb6a75bfb
kind: bug
title: 'fleet claude worker guard rejects a valid setup-token login: auth ok_match requires subscriptionType, which claude 2.1.325 auth status omits for CLAUDE_CODE_OAUTH_TOKEN'
seq: 3479
status: done
priority: p1
created: 2026-12-03T00:42:02.637576Z
assignee: claude-opus5.5-s773
sprint: 772
sprint_id: 236075b7-a000-5527-83f5-aea5f943fde6
sprint_title: Tessaro marketplace readiness for OpenAI and Anthropic
closed: 2026-12-03T01:10:31.38086Z
closed_by: claude-opus5.5-s773
---

Root cause (conductor, 2026-12-02, Sprint 772 provider demo): yoke pkg/fleet/baseline/tools/claude.yaml declares
auth ok_match = loggedIn true AND authMethod oauth_token AND subscriptionType "<any>"; CheckAuthOutput requires ALL.
With the documented route (claude setup-token -> vault claude-code-oauth-token -> CLAUDE_CODE_OAUTH_TOKEN in a fresh
per-worker CLAUDE_CONFIG_DIR), `claude auth status --json` (CLI 2.1.325) reports loggedIn true and authMethod
oauth_token but NO subscriptionType field, so every delegate to a claude binding fails "not logged in with a
subscription" and `bashy agent workers` reports claude missing. Classification: product defect (the guard assumes a
field the current CLI omits for token logins), not venue: reproduced directly with the same argv and environment.
The guard's stated purpose (an API-key login cannot pass) is already met by authMethod oauth_token (an API key reports
a different authMethod). Proposed fix: accept oauth_token with subscriptionType optional, keeping the lane args
(forceLoginMethod claudeai, empty apiKeyHelper). This changes a credential guard in yoke, with a full pin move into
bashy and ycode, so the owner decides first.
Separately, `bashy agent workers` / PrepareWorkerEnv read the token only from the process environment: run under
`bashy secret exec claude-code-oauth-token=CLAUDE_CODE_OAUTH_TOKEN -- ...` (or a host secrets.map binding).
