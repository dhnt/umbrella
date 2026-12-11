---
id: 91b8618db1c3
kind: task
title: Store submissions for Sprint 833's passing tools after rc.51 promotes (Claude directory/marketplace/connector, OpenCode ecosystem, MCP Registry)
seq: 4056
status: wontfix
priority: p1
labels:
    - discovery
    - release
created: 2026-12-11T06:07:35.260653Z
sprint: 839
sprint_id: 9d741984-c54d-57c4-a4ba-d666dd7e18e6
sprint_title: 'Agent store distribution: bashy MCP in Claude Code, OpenCode and the MCP Registry (public beta); other stores held'
closed: 2026-12-11T07:47:37.46307Z
---

Carried from Sprint 833 (closed 2026-12-10, 4/4 stories). Owner go: directive #1 on 833 ('go all or you make the call'): submit each store only after (1) its tool passed the front-door check (rc.50: Claude Code and OpenCode clean; Codex, agy, Muse not clean by construction on the dev-box venue -> on hold and reported; ZCode needs a CLI model) and (2) the approved pitch copy is live (cloudbox v0.18.105 live 2026-12-10; bashy kb 3fc2f83f ships in rc.51). Packages: docs/listings/ (claude-code, claude-directory, claude-connector, opencode, mcp-registry). Claude stores need the owner's signed-in claude.ai session via bashy browser live, owner confirms each submit; MCP Registry: mcp-publisher with the vault key mcp-registry-dhnt-io-ed25519-pem (io.dhnt namespace already proven by DNS); OpenCode: docs ecosystem PR. Write listing URL/version/status back to the tracker in docs/sprint-819-master-execution-plan.md.
