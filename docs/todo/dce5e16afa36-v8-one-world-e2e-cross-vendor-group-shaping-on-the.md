---
id: dce5e16afa36
kind: test
title: 'V8: one-world e2e: cross-vendor group shaping on the fleet-mirror venue'
seq: 3397
status: assigned
priority: p1
labels:
    - vendor-gateway
    - software-shaping
    - group-shaping
reporter: claude-opus5.5
created: 2026-12-01T05:10:12.452813Z
weave: 93
assignee: muse-wonder
sprint: 767
sprint_id: 4c0e3cf7-4b86-59d3-ae49-0c077e352ddf
sprint_title: 'One world: a mesh of vendor agent UIs on cloudbox/bashy for chat, collaboration and group shaping'
---

One scenario proving the mesh, after V2, V3, V6 and V7: three members of one circle on three fake vendor clients (distinct OAuth client ids, one using CIMD from V4 when delivered) plus one Klatch member. Steps: room chat with @mentions across all four; member A wishes a change to a shared app through shape_wish; member B previews it through the card and approves; member C undoes it; the shape ledger and room transcript show every step with member identity and client attribution; a member of another circle is refused everywhere. Runs in minutes with fakes; no live vendor accounts. Live cross-vendor rerun is an owner train item.

Spec: docs/sprint-767-master-execution-plan.md (Sprint 767, backlog: owner review before start). Rules: bashy is all you need; one group model (the hosting app audience on the outpost, Klatch model) and one agent model (assigned agents carry their member identity; never a roster agent); no cloudbox schema change unless a gap is filed first; start every story on current heads (CLAUDE.md); root cause before any fix; unit tests per story, one fleet-mirror e2e on the gate host. Commit trailers Sprint: #767, Story: #<seq>, Story-ID: <id>, Agent: <your agent name>. Public repo: no host names, addresses, home paths, personal names, account ids or credentials; hosted-repository internals stay out.

Owner-approved addition 2026-11-30: a DM scenario, member M on a fake client "muse" and member O on a fake client "dots": M relays a question, O's client drafts a reply that waits for O's approval (V6 draft mode), O is alerted by V10 bell and sends a quick reply from it through the V11 Klatch fast path with no model call; a delegate exchange stops at the V9 commitment gate (conditional: this delegate leg runs only when the V9 MVP follow-up, filed outside the active sprint, has been delivered; until then this story covers relay and draft only). All of it appears once, in order, in the room transcript with author, client and mode.

V13 connection leg (1ecee3eedaf6): use the fleet mirror and fake vendor settings pages. Discover the connector through the existing Sprint 697 block or server card and V5 skill. Exercise a YAML recipe up to the human consent screen, verify that consent stays pending, and check that a drifted recipe reports drift and produces the connect sheet from the same recipe.

## MVP leg first (conductor, owner 2026-12-01: KISS, the workflow works first)

Write the demo-journey leg as a fleet-mirror scenario on fake clients: three members on fake vendor clients
("duet" owner web-only, "dots" admin with outpost and satellite, "muse" contractor with outpost): room
brainstorm (room_post/room_read), share a Drive-sourced file via share-docs with approval, shape wish ->
preview (text) -> owner approve -> undo via the typed shape tools. Build it against the V2/V6/V7/V17
branches as they land (stub a tool with a clear BLOCKED check until its branch merges, never fake a pass).
Must finish in minutes. Hosted repo script/e2e_fleet; run on the gate host or a throwaway fleet per the
kb runbook.

## Gateway MVP rerun (2026-12-02)

On hosted candidate `4ff4be3` with Bashy `1fa2d4a8`, the contractor's first
wish over the gateway built a candidate. Repeating the wish with the same key
returned the same completed task, but the reply reported the wrong route and
appended command status text to the typed JSON. The gate stopped there after
362 seconds. The saved result had the correct route and JSON, so the failure
was in the gateway's replay response. A regression test reproduced both wire
differences with one host call.

**Gateway MVP passed** on hosted candidate `8577678` (dev base `8943883`)
with Bashy `1fa2d4a8`, Yoke `f1e2d025`, and Outpost `0ce4974`. The
`gateway-mvp` fleet mirror exited 0 in 370 seconds with 482 passing checks.
Three distinct fake OAuth clients posted and read attributed mentions once,
in order. The contractor's same-key wish returned the original task and
candidate, the text preview left the active version alone, the owner's
digest-bound approval activated the verified revision, and the owner's undo
restored the baseline. The ledger recorded a single undone attempt with
member, owner, and vendor attribution. Admin and contractor approval and
undo calls were refused. The other circle was refused room access, app
discovery and open, and all eight typed shape calls. The gateway regression
and V13 OAuth install-route checks passed in the same run. Focused Bashy and
gateway tests passed, including the regression for replaying the stored reply.

This is the three-client MVP verdict. The fourth Klatch participant,
card-rendered preview, DM journey, and a participating CIMD client were outside
this run. The no-human leg remains dependent on D9.

## Cast update (owner, 2026-12-01)

The contractor's client is Muse Code (Meta's CLI) connected to the gateway as a remote MCP server (catalog
entry `muse` cli: .muse/settings.json mcpServers streamable_http), not the hosted Meta AI app (connectors in
early access). Live set for the real demo: Claude web (owner), ChatGPT/dots (admin), Muse Code CLI
(contractor); Gemini/Spark and agy later.

## Gateway mirror verdict (2026-12-02)

Gate candidate `cc29aab` with Bashy `d3e06475`, Yoke `f1e2d025`, and Outpost
`0ce4974`: three distinct fake OAuth clients posted and read attributed room
mentions. The other circle could neither access the room nor discover or open
the shared app. Gateway and shape unit checks passed.

**Gateway MVP failed in six minutes.** The contractor's `shape_wish` returned
`shape: host owner identity is not configured`. The gateway run stopped before
preview, approval, undo, and the typed shape refusal checks. The separate
shaped-app fixture check passed the local lifecycle. V8 stays open.

## Gateway owner identity failure (2026-12-02)

The failed contractor wish on gate candidate `cc29aab` reached the shape
service as an authenticated member. Code inspection at the tested revisions
found a product defect in Bashy: it read the legacy outpost owner field,
while registration through the current pairing flow writes the owner in
the pairing record. The fleet fixture used the real pairing flow and did
not need an injected owner. The older gateway unit fixture exercised only
the legacy field, so it missed the pairing mismatch.

Bashy candidate `98626443` reads the owner from the current pairing record
and retains legacy owner lookup for legacy-only outposts. All four focused
owner lookup cases passed locally. The signed MCP regression and the
`gateway-mvp` fleet rerun with the shaped app are pending the gate release
window. The gateway MVP remains open.

## Review of run 93 (conductor, 2026-12-01): partial, not accepted yet

Branch bashy `s767-v8-mvp` (da4d2e3f, b97910eb; carries V17 f74ffe54). Good: the shape leg on three fake
clients (muse wish, duet preview/approve/undo, ledger order and attribution, member approve refused,
outsider refused) and a room leg on the real meet backend (attributed posts, outsider refused). Gaps before
acceptance:
1. The share-docs leg is only a file-existence check (`os.Stat`); that proves nothing. Run the share-docs
   flow (or its test) from this leg, or log BLOCKED.
2. All legs run on the per-site MCP and bashy internals, not through the gateway `https://ai.dhnt.io/mcp`
   that the vendor assistants use. Once V2/V6/V7 merge, add the gateway leg in the hosted fleet scenario
   (the brief's `script/e2e_fleet`), reusing these assertions.
3. Add the visitor wish leg (signed-in visitor wish, then owner approve).
Parked with the other bashy branches until the rc.42 tag.

## Review of run 115 (conductor, 2026-12-02): share-docs leg accepted; one leg left

Bashy branch commit `541f3a69` (on `s767-v8-mvp`), `TestE2EFleetMVP` green with `GOWORK=off`.
1. Share-docs gap: closed (the leg runs the share-docs flow tests; a failure fails the scenario).
2. Visitor wish: **dropped (conductor correction of the run 93 review).** In A/O/C only members wish (A, C)
   and only the owner approves; a signed-in visitor has no shaping role. Keep the refusal as an ordinary
   assertion (refused, nothing in the ledger), not a BLOCKED line.
3. **Remaining: the gateway leg.** V2, V6 and V7 are merged, so it is unblocked. In an isolated private
   worktree of the hosted repository at current dev, add the leg to the fleet scenario (`script/e2e_fleet`):
   the same three fake vendor clients reach the gateway with distinct OAuth client ids and run room
   post/read with @mentions, shape wish -> preview -> owner approve -> undo, and the outsider refusal,
   reusing this branch's assertions. Run it on the gate host; keep hosted internals and raw evidence in the
   private repository; record here only the wire-level verdict and the exact candidates. Must finish in
   minutes.
4. `GOWORK=off`: the umbrella's yoke gitlink is behind the yoke that bashy pins; the rc.43 release bumps the
   gitlinks. Not a V8 defect.
5. The bashy branch merges after the rc.43 candidate is frozen (not "rc.42").

## No-human leg (owner, 2026-12-02; depends on D9 2f0b1e964257)

Add to the gateway leg once D9 lands: the owner sets `auto` for the shared app; a member's passing,
in-scope wish goes live with no human step (ledger shows the owner's policy as the activator, member and
client attributed, the owner notified); a candidate needing a non-delegable atom escalates to the owner
and waits; the outsider refusals stay. The gateway leg branch is `s767-v8-gateway` (private, `4d13e06`);
V2, V6 and V7 ARE merged on hosted dev (1168d0f, 7c0a9ff, eec1b7a); a shaped-app fixture and
`E2E_SHAPED_APP` are still needed.

Conductor (2026-12-02): hosted candidate pushed as private branch `s767-v8-gateway-r2` (`cc29aab`). Next run:
root-cause `shape: host owner identity is not configured` before any fix (where the shape service reads the
host owner, how a paired outpost and the fleet scenario provide it; classify product, test fixture or venue
and record it here), then fix it where the cause lives and rerun the gateway scenario on the gate host once
directive #20 (release quiet window) is lifted.

Conductor: fix merged on bashy main as `1fa2d4a8` (targeted `GOWORK=off` agentos tests green); classified: product defect. Gate rerun after directive #20 is lifted.

Conductor (2026-12-02): hosted scenario leg and the replay fix merged on dev (`9b292b8`, `8577678`; reviewed: typed shape replays return the stored sync reply, one host call). Open: the no-human leg after D9; the Klatch participant, card preview, DM journey and CIMD client legs per the card.

Conductor (2026-12-02): no-human leg merged on hosted dev (`6da5d1e` + `e97f409`): widening to auto needs the owner's digest-bound confirmation; a passing member wish goes live with no candidate approval, attributed to member and client; one owner notice with undo instructions; a passing spend candidate stays pending for the owner. Syntax and fake-shaper checks only; runtime in the consolidated verification.
