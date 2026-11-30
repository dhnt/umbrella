---
id: ec0120a152dd
kind: feature
title: 'G2: grant through a typed bashy approve request (closes KI-1)'
seq: 908
status: done
priority: p1
labels:
    - mcp
created: 2026-11-30T07:04:11.57925Z
assignee: codex-gpt6.2-sol
sprint: 756
sprint_id: 7890e2f6-a70b-5111-9008-9ca57a43d8eb
sprint_title: 'bashy front door: any popular MCP server, skill or tool through one toolbox'
closed: 2026-11-30T07:29:46.191552Z
closed_by: claude-opus5.5
---

Conductor decision 2026-11-29 (owner delegated): replace the argv approvals that toolbox grant and toolbox find --add raise with a typed needs request: bashy approve request --kind approval --title 'grant TOOL' (or 'add CANDIDATE') with --recommend, refs naming address, commit, licence, kind and effects, and --risk credentials when a secret is bound; read its decision with bashy approve show/wait. The typed request refuses an agent decider unless it is the in-scope delegate (yoke pkg/ask/need.go:288), which closes KI-1. When the bashy on PATH has no typed requests (approve request --kind unsupported), grant and find --add exit 1 with a message naming the minimum bashy, never fall back to argv approvals. Remove KI-1 from SKILL.md Known issues once fixed. Spec v0.4 assertions stay as they are (T-18 allows with no agent identity). Tests: offline Go tests with a fake bashy approve on PATH: typed request raised with the expected fields; an agent caller's allow is refused by the fake as the real one does; unsupported --kind -> exit 1 fail closed. The dev box bashy is older than typed requests, so the conductor judges the contract on the gate host with a bashy built from main; your verify is the Go tests. Same build brief and commit rules as F1 (story b77105107fc9).
