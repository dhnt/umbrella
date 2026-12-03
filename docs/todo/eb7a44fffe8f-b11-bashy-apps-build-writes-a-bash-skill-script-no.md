---
id: eb7a44fffe8f
kind: feature
title: 'B11: bashy apps build writes a Bash# skill-script, not only a read-only GET tool definition'
seq: 3506
status: done
priority: p2
labels:
    - app-bridge
reporter: claude-fable5.2
created: 2026-12-03T19:28:51.859812Z
assignee: codex-gpt6-sol
sprint: 781
sprint_id: 0d44959a-b00b-521b-bcd3-fec3ea8ffe1e
sprint_title: 'App bridge: bashy as the one connector a vendor assistant needs (find, add and use everyday apps from the chat)'
closed: 2026-12-03T22:23:35.881404Z
closed_by: claude-fable5.2
---

Residual 2 of B2. Today build accepts one shape: an http tool definition with method GET. An app whose API needs a write, more than one call or any glue cannot be built. Behavior: build may also produce a Bash# skill-script with typed arguments, a guide block and a fake-door test, under the same containment, declared-host check, conform lint and digest-bound approval; any effect beyond read and net is listed in the approval and never granted by default. Verification: fixture builds for a read tool definition and for a skill-script with one write; the write is refused without its effect approved; a script changed after approval is refused.

Plan: docs/sprint-781-master-execution-plan.md. Design: docs/design-portal-discovery.md. Languages (owner rule): new code is Go, skills are Bash#, third-party packages only inside a Bash# fenced block. Work inside your run workspace only; branch from the current bashy default branch; push your branch; targeted unit tests only; no gate host or other test host until the release freeze ends.
