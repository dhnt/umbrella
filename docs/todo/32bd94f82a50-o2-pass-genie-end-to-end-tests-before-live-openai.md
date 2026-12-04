---
id: 32bd94f82a50
kind: test
title: 'O2: Pass Genie end-to-end tests before live OpenAI testing'
seq: 3521
status: done
priority: p1
created: 2026-12-03T21:07:08.526281Z
assignee: codex-9b722181
sprint: 783
sprint_id: 50e7c7fd-0341-564c-bf48-01cb704ffb20
sprint_title: OpenAI app bridge pilot
closed: 2026-12-04T14:25:34.02636Z
closed_by: codex-9b722181
---

Depends on O1 and the sprint start gates. Extend Sprint 781 B8 with real Bashy Genie, scripted model responses, isolated registries and fixture credentials. Exercise the local and test gateway routes. Start with an isolated install, pair a disposable Bashy host, connect, and assert the actionable unpaired-account response. Cover host selection, discovery, add, build, OAuth, inventory, approval and resume, tool invocation and removal for supported routes. Assert tool calls, host state and audit evidence. Cover denial, stale approvals, duplicate retries, offline hosts and credential redaction. Reuse the protocol test client to cover form, URL-only and absent elicitation capability profiles, independent of vendor names. Acceptance: the suite passes on Windows, macOS and Linux before any live OpenAI test. No paid model or vendor account required.
