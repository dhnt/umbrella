---
id: ed458cabd7f8
kind: test
title: 'V12: final owner acceptance: dots, Duet, Muse and Spark in one bashy meeting with a brainstorm, a form and a viewer'
seq: 3405
status: done
priority: p1
labels:
    - vendor-gateway
    - owner-run
    - group-shaping
reporter: claude-opus5.5
created: 2026-12-01T06:40:46.341209Z
assignee: qiangli
sprint: 767
sprint_id: 4c0e3cf7-4b86-59d3-ae49-0c077e352ddf
sprint_title: 'One world: a mesh of vendor agent UIs on cloudbox/bashy for chat, collaboration and group shaping'
closed: 2026-12-02T22:09:16.510508Z
closed_by: claude-opus5.5
---

Owner-run final test after the sprint's stories land (release-train item, not sprint e2e). The owner signs in to all four always-on vendor agents, each connected to https://ai.dhnt.io/mcp as a custom connector:
1. All four join one bashy meeting (a room on the hosting outpost, Klatch as the fast backend) and exchange messages with @mentions.
2. A bashy brainstorm session: open it from each agent (card where the host renders MCP Apps, otherwise the open-link fallback), add and vote ideas.
3. Show a bashy form, answer it from at least two agents.
4. Show a bashy viewer book.
Record per agent: connected or not, which ladder step worked (inline, fullscreen, embedded, open-link), what failed. Agents whose vendor blocks the connector are recorded as vendor gaps with the evidence, not as product failures. PoC level is accepted by the owner.
Depends on V1 (run early with all four), V6, V7, V10, V11; brainstorm and viewer are added to the proof apps.

## Owner ruling 2026-12-02: automated acceptance; sprint closure never depends on the owner

Converted from an owner-run test into an automated leg of the hosted gateway fleet scenario (sandbox, fake
accounts, gate host, minutes). The live run with real vendor apps is an optional post-go-live check; findings come
back through software shaping.

Automated acceptance:
1. Four fake vendor clients, each a distinct OAuth client of a different circle member, one of them joined
   through Klatch: all four in one bashy meeting, @mentions delivered in order with member and client attribution.
2. Brainstorm: each client opens it (one fake host renders the MCP Apps card, the others take the open-link
   fallback); each adds an idea and votes; the board shows four ideas and the votes with attribution.
3. Form: shown in the meeting, answered from two clients; answers attributed; a non-member cannot answer.
4. Viewer: a book opened from one client by reference.
5. Per client the ladder step taken (inline card or open-link) is recorded in the scenario output.
6. A member of another circle is refused at every step.
Unit tests plus this leg; must finish in minutes.

## Automated leg (review #30 rework, 2026-12-02)

The leg now runs through the gateway in the hosted fleet scenario
(script/e2e_fleet, gateway-mvp): four fake vendor clients — duet (owner),
dots, muse and spark (spark through the Klatch fast backend) — join one
Meet room through the gateway room tools (V6), open brainstorm, form and
viewer through apps_list/app_open (V7), and act on the opened apps as
their own member identity (brainstorm ideas and votes, a form answered
by two, a viewer book opened by reference). The ladder step is observed
from each app_open reply — inline when it carries an MCP Apps ui://
resource (_meta.ui.resourceUri, V3), open-link otherwise — and logged per
client, never assumed. A non-member cannot answer the form; an outsider
is refused at every step. The earlier site-MCP test stays as a
unit-level guard on the bashy s767-v12-fleet branch.

Wire verdict: implemented and committed in an isolated hosted worktree
at current dev (conductor pushes); python syntax check and a ladder
unit probe pass. Not yet run — it executes in the next consolidated
verification on the gate host.

Conductor (2026-12-02): run 135 hit its time limit; the hosted leg is preserved on private branch `s767-v12-fleet` (`746e754`, four commits incl. room-handle and relay-post fixes from a partial gate run). Missing: the single-person leg (#31). Next run continues from that branch.

Conductor (2026-12-02): V12 legs merged on hosted dev as `7ef42ee` (fast-forward; the branch carried its own merge of dev): four-client leg (rooms, brainstorm with four ideas and attributed votes, form by two, a non-member refused, the same viewer book for every client, display path observed per client) and the single-person leg (one person and one client: meeting, brainstorm, form, viewer, wish -> preview -> own approval -> undo). Runs in the post-release gate rerun; V12 closes on that green run.
