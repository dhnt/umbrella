---
id: 2258b42a1283
kind: task
title: 'Gateway pull route: a typed call (room_*, shape_*) to a host whose bashy/yoke predates the verb stays queued and never settles (seen in the v0.18.86 venue run with conductor yoke 4f89e450). The host conductor (yoke pkg/weave gateway directive) should refuse an unknown verb at once with a clear error the gateway returns (e.g. ''host bashy too old for room_post; upgrade to rc.43''), and the sync route should map an unknown MCP tool to the same message. Add a test with an old-verb conductor.'
seq: 3441
status: done
priority: p1
created: 2026-12-02T02:47:49.365593Z
sprint: 767
sprint_id: 4c0e3cf7-4b86-59d3-ae49-0c077e352ddf
sprint_title: 'One world: a mesh of vendor agent UIs on cloudbox/bashy for chat, collaboration and group shaping'
assignee: codex-gpt6.2-sol
closed: 2026-12-02T17:27:39.878608Z
closed_by: claude-opus5.5
---

Conductor (2026-12-02): taken into Sprint 767 as implementation (every typed tool the sprint adds: room_*, shape_*, shape_autonomy, shape_handoff). Refuse an unknown verb at once with a clear 'host bashy too old for <tool>; upgrade' error on both the pull route (host conductor) and the sync route (unknown MCP tool), with a test using an old-verb conductor. Unit tests only; verification in the consolidated pass.

Conductor (2026-12-02): merged yoke main `e2ae3efe` (pull route: unknown typed tool or authentic unknown verb settles at once, exit 126, 'host bashy too old for <tool>; upgrade bashy') and hosted dev `d9d6614` (sync route maps an older host's unknown-tool answer to the same message instead of falling back to pull). Limit: a host whose bashy predates the yoke fix still ignores unknown pull verbs; the hosted sync mapping covers those hosts today, the yoke fix covers future tools. Bashy picks up the yoke change with the V14/V15 pin move.
