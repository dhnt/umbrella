---
id: 1cf12acaa469
kind: feature
title: 'O1: Approve Bashy app actions inside OpenAI'
seq: 3520
status: done
priority: p0
created: 2026-12-03T21:07:08.069213Z
assignee: codex-9b722181
sprint: 783
sprint_id: 50e7c7fd-0341-564c-bf48-01cb704ffb20
sprint_title: OpenAI app bridge pilot
closed: 2026-12-04T17:12:43.343328Z
closed_by: codex-9b722181
---

Start only after Sprint 781 closes and the Sprint 779 release manager announces freeze end. Reuse the host-owned digest-bound approval flow. Exercise it unattended with scripted MCP decisions and an isolated host. A valid fixture decision lets the exact reviewed host, action and digest execute once. Denied, expired, changed or unsupported approvals leave the action pending or unexecuted as appropriate. Require automated staging evidence of verified connector transport before activating browser app review. Native UI review in Codex TUI and ChatGPT Work is optional post-live QA.
