---
id: b5400669fe95
kind: feature
title: 'V14: Shape button agent picker: hand shape requests to my own assistant (dots, Duet, Spark, Muse), my outpost or satellite, or the site owner''s agent via the room or queue'
seq: 3407
status: done
priority: p1
labels:
    - vendor-gateway
    - shape-button
reporter: claude-opus5.5
created: 2026-12-01T10:07:49.630444Z
sprint: 767
sprint_id: 4c0e3cf7-4b86-59d3-ae49-0c077e352ddf
sprint_title: 'One world: a mesh of vendor agent UIs on cloudbox/bashy for chat, collaboration and group shaping'
assignee: muse-wonder
closed: 2026-12-02T17:27:26.233265Z
closed_by: claude-opus5.5
---

Owner ruling 2026-12-01. The vendor agent UIs cannot be embedded (checked live: chatgpt.com and dots allow only 'self' plus OpenAI's own extensions; claude.ai and Duet send SAMEORIGIN; gemini.google.com sends DENY; meta.ai is blank in a frame; third-party cookies would also break sign-in). So the Shape button gets an agent picker that hands the request off instead of framing.

Scope:
- The Shape button (page, extension popup) offers "who shapes this":
  - my own assistant (dots, Duet, Spark, Muse, or any connected vendor UI);
  - my dhnt outpost or satellite agents;
  - the site owner's agents.
- The choice posts the shape request to the page's shape room or task queue, addressed with @NAME. The chosen agent pulls it through the connector (room_brief or task), claims it under a renewing lease, shapes, and posts the candidate back for the person's approval. This is the pull loop from docs/design-agent-ui-portal.md.
- This story absorbs backlog 5c40de2dad8e (hosted agents claim work): the minimal claim and lease it needs.
- The list of choices is data: the member's connected clients from OAuth attribution, the fleet, and the site owner's published agents. No vendor names in code.

Acceptance:
- In the V8 e2e, a fake "dots" client claims a shape request made from the Shape button, a candidate comes back, and the person approves it.
- An outpost agent and a site-owner agent take the same path.
- An unclaimed request times out visibly. A second claimer is refused while the lease is live.
- Unit tests.

## Delivery record, run 126 (2026-12-02, claude-fable5.2)

Candidates (local commits, not pushed; the conductor pushes):

| Repository | Branch | Head | Base |
|---|---|---|---|
| yoke | `s767-v14-shape-handoff` | `81b36a5b` | main `f1e2d025` |
| bashy | `s767-v14-shape-handoff` | `9999928c` | main `1fa2d4a8` |
| hosted (private worktree named after the story) | `s767-v14-shape-handoff` | `60ef041` | dev `1b9743c` |

The bashy pin names yoke `81b36a5b`; it resolves once that yoke branch is pushed unchanged (push yoke first). The WIP commit of run 112 is squashed into `81b36a5b` with `Story: #3407`.

What it is: `docs/vendor-chat-gateway-mvp.md`, "Shape hand-off wire contract". The request, the claim and the lease live on the hosting outpost (`yoke/pkg/meet`, claim ledger kind `shape-request`); the Shape form (`yoke/pkg/webconsole`) and the extension popup read the picker from the server; `bashy mcp serve --outpost` serves `room_brief` and `shape_handoff`; the hosted gateway forwards both.

Directive #21, "the failing new hub hand-off test": the yoke browser test `TestDOMGenieHandsOffToPickedAgent` was the one preserved red at the run-112 timeout. Root cause (test-exposed product defect): the picker row was hidden until the list arrived, so it appeared late and moved the buttons below it out from under a click already on its way. Fix where the cause lives: the row holds its place from the start and is disabled until the list arrives. Green 4 of 4 local runs after the fix. The hosted hand-off test in the gateway's handler package is Linux-only and has NOT been run on this candidate (see below); if that is the test meant, its verdict is still owed.

Acceptance, by evidence on these exact heads (dev box, macOS, fresh runs):

| Acceptance | Evidence | Verdict |
|---|---|---|
| a fake "dots" client claims a request made from the Shape button; a candidate comes back; the person approves | bashy `TestE2EFleetShapeHandoff` step 1 (through the outpost MCP entry point, signed member stamp, OAuth client attribution); the button's side: yoke `TestShapeFormHandsOffToPickedAgent`, `TestDOMGenieHandsOffToPickedAgent` (tag `verifydom`), `TestShapePickedAssistantGetsARequestItClaims`, extension `shape_test.cjs` 35/35 | pass, local |
| an outpost agent and a site-owner agent take the same path | same e2e, steps 3 and 4; yoke `TestShapeHandoffToFleetAndOwnerAgents` | pass, local |
| an unclaimed request times out visibly | same e2e, step 5 (expiry in the asker's `room_brief` and once in the room); yoke `TestShapeRequestUnclaimedExpiresVisibly` | pass, local |
| a second claimer is refused while the lease is live | same e2e, step 2; yoke `TestShapeClaimLeaseRefusesRenewsAndLapses` | pass, local |
| unit tests | yoke `pkg/meet`, `pkg/weave`, `pkg/webconsole`, `pkg/browser/live`, `cmds/browser`: ok; bashy `internal/agentos` targeted (`TestE2EFleetShapeHandoff`, gateway room and MCP gateway tests) with `GOWORK=off`: ok; bashy vet and Windows cross-build: ok | pass, local |
| no vendor names in code | yoke `TestGenieScriptHasAgentPickerAndNoAgentNames`, `TestPopupHasTheAgentPicker` | pass, local |

Not run, owed on the gate host after directive #20 is lifted (owner: the conductor or the next V14 run):

1. hosted handler tests for the two forwarded tools on `60ef041` (Linux-only package; it compiles for Linux, nothing was executed; the dev box has no working container engine in the worker sandbox);
2. the gateway-mvp fleet scenario with the hand-off leg on these three heads, with the Sprint 646 scenario as the regression guard;
3. the full `go test ./internal/agentos` and the yoke suites on Linux.

Until 1 and 2 pass, the "in the V8 e2e" acceptance line is met only by the sealed bashy leg on fakes, not through the real gateway.


Conductor (2026-12-02): candidates pushed as branches `s767-v14-shape-handoff`: yoke `81b36a5b`, bashy `9999928c`, hosted `60ef041` (private). Merge after the gate-host runs (hosted handler tests, gateway fleet scenario with the hand-off leg, full Linux suites) once directive #20 lifts; yoke and the bashy pin land together.

## Integration record, V14+V15 rebase run (2026-12-02, muse-wonder, directive #27b)

Rebased onto current mains (yoke `e2ae3efe`, bashy `145e9464`, hosted dev `d9d6614`), local commits, not pushed; the conductor pushes (yoke first, the bashy/ycode pins name its head):

| Repository | Branch | Head |
|---|---|---|
| yoke | `s767-v14-shape-handoff` | `bed33361` |
| yoke | `s767-v15-open-in-assistant` | `6ecc5494` |
| bashy | `s767-v14-shape-handoff` | `5571582e` |
| bashy | `s767-v15-open-in-assistant` | `9b20efc7` (pin commit on `9182cbbf`) |
| ycode | `s767-v15-open-in-assistant` | `1b264e4` (pin to yoke `6ecc5494`) |
| hosted (private worktree `cloudbox-s767-v14`) | `s767-v14-shape-handoff` | `b41f707` |

Notes: the old bashy V14 pin commit was dropped in the rebase (superseded by the coupled pin move to `6ecc5494` in root, `custom/`, `optional/` and `yoke/` modules, with ycode on the same yoke). The hosted rebase conflict in `gateway_rooms.py` kept dev's three-post @mention assertion and added the hand-off leg call before the return; the file compiles (`py_compile`). Local targeted verification only, per directive #26 (no gate runs): bashy `go vet ./cmd/bashy` clean; `GOWORK=off go test ./internal/agentos -run 'TestE2EFleetShapeHandoff|TestGatewayConnectLaunch|TestGatewayConnect'` ok; yoke `pkg/meet` + `pkg/webconsole` shape tests ok with `WEAVE_ISSUE` unset (the one failure with it set is the documented weave-run refusal, not this change); ycode `go build ./...` ok. The consolidated gate verification (hosted gateway-mvp fleet scenario incl. hand-off leg, Sprint 646 guard, full Linux suites) remains the conductor's, per #26/#27.

Conductor (2026-12-02): merged on mains: yoke `6ecc5494`, ycode `34ea3ac` (pin redone on ycode main), bashy `1c1d8388` (`aedcf23a`, `d93a2801`, coupled pins), hosted dev `b41f707`. Standalone targeted tests and `go vet ./cmd/bashy` green. Consolidated verification next.
