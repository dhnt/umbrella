---
id: 5c40de2dad8e
kind: feature
title: 'Hosted agents claim work: address a gateway task to a member''s vendor agent (@O.dots), claim, status'
seq: 3401
status: todo
priority: p1
labels:
    - vendor-gateway
    - fleet
    - hosted-agents
reporter: claude-opus5.5
created: 2026-12-01T06:23:23.398601Z
sprint: 846
sprint_id: 6d737219-a3f7-577c-9839-959ae3e1f27b
sprint_title: 'Shape bashy from vendor assistants: validate the route from Duet, Dots and Spark and add the missing pieces'
---

Follow-up to Sprint 767 (after V6 rooms and V7 apps land). Owner direction 2026-11-30: bridge the hosted always-on agents (dots, Muse, Duet, Spark) over cloudbox the way bashy bridges the CLI agents (codex, claude, agy, opencode) on a host. Hosted agents cannot be launched or steered (no inbound API), so they pull.
Gap: the gateway task records (Sprint 646 pull route, public wire /api/v1/tasks) serve the user's own chat session; a conductor (a sprint manager or another agent) cannot hand a task to another member's hosted agent.
Scope: a task can be addressed to @MEMBER or @MEMBER.CLIENT through the existing @NAME resolver; the addressed hosted agent sees it on its next call (tasks addressed to me, through the existing task tool or one added argument), claims it, posts progress and a result by reference; claim has a lease that renews on each call and lapses back to open; consequential results go through the existing approval (shape candidate, digest approval). Conductor side reuses the existing verbs that already list and post gateway tasks; no new verb unless none fits (record which). The V5 skill gains the pull loop: check tasks and room_brief on a schedule, claim, work, post, wait for approval.
Acceptance: sealed e2e with fakes: a conductor posts a task to @O.dots in a room; fake client dots (member O) claims and completes it; a fake codex worker on the outpost and a fake Duet client (member M) work on the same Notepad item from the same room; a lapsed claim returns to open; another circle's agent cannot see or claim it. First live trial (owner): one dot and one Duet session claim tasks next to a codex worker on Notepad.

Design: docs/design-agent-ui-portal.md (hosted agents as fleet members; tools through agent UIs). Rules: standards only (MCP, OAuth, MCP Apps), no vendor-specific code, vendor differences are configuration; one agent model (assigned agents carry their member identity, never a roster row); reuse before adding (name the existing verb or record you extend); start every story on current heads (CLAUDE.md); root cause before any fix; unit tests per story, one sealed e2e with fakes on the gate host. Commit trailers Sprint: #<the sprint that takes this up>, Story: #<seq>, Story-ID: <id>, Agent: <your agent name>. Public repo: no host names, addresses, home paths, personal names, account ids or credentials; hosted-repository internals stay out.

## Absorbed in part by Sprint 767 V14 (b5400669fe95), 2026-12-02

V14 delivers the minimal claim and lease for shape requests: a request addressed `@MEMBER.CLIENT`, a fleet agent or an owner-published agent in the page's shape room; the agent sees it in `room_brief`, claims it with `shape_handoff` under a lease that each call renews and that lapses back to open; the candidate goes back by reference for the asker's approval; another circle's member is refused. Contract: `docs/vendor-chat-gateway-mvp.md`, "Shape hand-off wire contract".

Still open here: a conductor addressing a general gateway task (not a shape request) to another member's hosted agent, progress posts, the V5 skill's scheduled pull loop, and the owner's live trial.
