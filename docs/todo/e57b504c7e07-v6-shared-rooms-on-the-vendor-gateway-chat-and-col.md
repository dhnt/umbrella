---
id: e57b504c7e07
kind: feature
title: 'V6: shared rooms on the vendor gateway: chat and collaborate across vendor UIs'
seq: 3395
status: done
priority: p1
labels:
    - vendor-gateway
    - software-shaping
    - group-shaping
reporter: claude-opus5.5
created: 2026-12-01T05:10:11.824855Z
assignee: codex-gpt6.2-sol
sprint: 767
sprint_id: 4c0e3cf7-4b86-59d3-ae49-0c077e352ddf
sprint_title: 'One world: a mesh of vendor agent UIs on cloudbox/bashy for chat, collaboration and group shaping'
closed: 2026-12-02T01:47:14.536447Z
closed_by: claude-opus5.5
---

Goal: members of one circle, each in their own vendor UI (Claude, ChatGPT, Gemini, an IDE agent), talk and work in the same room. The vendor UI is that member's assigned agent: it acts with the member's exact identity from the OAuth token / relationship stamp, plus a client attribution (which vendor). No new agent kind, no roster row.
Scope: typed gateway tools over the existing bashy meet room verbs, forwarded on the sync/pull router to the hosting outpost: room_list, room_brief (what changed and what needs you; the pull answer to no vendor push), room_read, room_post (with @NAME addressing through the existing resolver), room_ask, room_join (invite/audience checks stay the host's). Pending approvals and @mentions stay notified through the existing notify path. Room thread card on the V3 framework, text fallback default.
Acceptance: fleet-mirror scenario with two fake clients (distinct OAuth client ids, two members of one circle): both list the room, one posts with @mention, the other sees it in room_brief; a non-member is refused; transcript entries carry member identity and client attribution.

Spec: docs/sprint-767-master-execution-plan.md (Sprint 767, backlog: owner review before start). Rules: bashy is all you need; one group model (the hosting app audience on the outpost, Klatch model) and one agent model (assigned agents carry their member identity; never a roster agent); no cloudbox schema change unless a gap is filed first; start every story on current heads (CLAUDE.md); root cause before any fix; unit tests per story, one fleet-mirror e2e on the gate host. Commit trailers Sprint: #767, Story: #<seq>, Story-ID: <id>, Agent: <your agent name>. Public repo: no host names, addresses, home paths, personal names, account ids or credentials; hosted-repository internals stay out.

Owner-approved additions 2026-11-30 (docs/research-agentic-ui-as-messenger.md): (1) rooms and DMs are also MCP resources (room://...) so clients that support resource subscriptions get updated notices; room_brief stays the pull answer for the rest, and always-on vendor agents (dots, Muse) poll it on a schedule. (2) Every post is marked by mode: relay (the person wrote it, the agent carried it), draft (the agent wrote it, the person approved), delegate (agent to agent, gated by V9). (3) A per-member posting level maps to the autopilot levels observe/approve/auto. (4) Members not in a vendor UI are told through V10 bell; posts that need no model go through the V11 Klatch fast path. Acceptance adds: a DM between two fake clients; a draft post waits for approval; mode markers in the transcript.

## MVP for the demo (conductor, owner 2026-12-01: KISS, the workflow works first)

Only `room_list`, `room_read` and `room_post` on the gateway, backed by the existing bashy meet rooms of the
caller's circle, with membership enforced and each post attributed to member + client (vendor). No
subscriptions, no posting modes, no delegate (later). A non-member is refused. Two fake clients ("dots",
"muse") post and read in one room: the V8 leg. Hosted gateway work in a fresh private cloudbox worktree off
`origin/dev`; bashy side only if a verb is missing (bashy main frozen until rc.42: branch only). Tests on
the gate host.

## Review of run 90 (conductor, 2026-12-01): hosted half only; rework

Hosted branch `s767-v6-room-mvp` (6b1e933) adds `room_list`, `room_read` and `room_post` on the gateway
(scopes, input limits, idempotency, client attribution, audit) and a fleet scenario. Missing: the host side.
No yoke, bashy or outpost code handles the `room_*` calls the gateway routes to a host, so a live post fails.
Rework, KISS:
1. Host side: the outpost/bashy side answers `room_list`, `room_read`, `room_post` from the existing meet
   rooms, checking the Meet app audience and room attendees, recording the member as speaker and the
   OAuth client as attribution (as the contract in docs/vendor-chat-gateway-mvp.md says). Reuse the path
   V2's typed shape tools use on the sync and pull routes; no new transport.
2. One test from gateway call to host transcript (fake client to meet room and back).
3. Split b025e56 ("Bind pair-once host grant reads to the paired identity") out: it is a security fix
   outside this story. Keep it on its own branch and say what it fixes; the conductor files and reviews it
   separately.
4. Rebase the hosted branch onto current `dev` (V2 and V7 landed at 7c0a9ff; keep both tool sets).
bashy main is frozen until the rc.42 tag: bashy changes on a branch. Hub handler tests need Node 22 on
the gate lane (todo a2b0b705).

## Landed (conductor, 2026-12-01)

Rework run 95 (codex-gpt6.2-sol) added the host side. Gate host fresh runs: yoke 69b7ac6 (pkg/meet, pkg/weave,
pkg/fleet ok), bashy 27809c8 (agentos gateway/room/MCP tests ok), hosted 7c269e1 (handlers with Node 22,
api ok; vet clean). Landed: hosted `dev` 7c269e1, yoke `main` 69b7ac6f. bashy `s767-v6-room-host` (27809c8b)
waits for the rc.42 tag. The unrelated security fix is split to its own branch and todo for review. Live use
follows the next cloudbox release and the bashy release that carries 27809c8b.
