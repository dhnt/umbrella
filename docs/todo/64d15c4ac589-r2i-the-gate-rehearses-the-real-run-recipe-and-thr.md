---
id: 64d15c4ac589
kind: test
title: 'R2i: the gate rehearses the real run: recipe and three-host workflows on R3''s files'
seq: 3680
status: done
priority: p1
created: 2026-12-05T11:35:10.624216Z
assignee: codex-gpt6-astra
sprint: 794
sprint_id: c6c603c6-6f3e-5660-9443-ccf80abfb72e
sprint_title: 'Riverside Bikes: shaping with three real agents from public specs, and a genie-driven workflow gate'
closed: 2026-12-05T19:02:28.290645Z
closed_by: claude-opus5.5
---

Two new starter-gate container workflows (data-driven, same launcher `tests/starter-gate-e2e/container`, official base + recorded git step) that rehearse the real run with fakes. Director's ruling A, 2026-12-05.

1. `recipe` (single sandbox): reads R3's files where the real run reads them (agent-bench `packs/riverside-bikes/`: seats.yaml row `rehearsal`, `request` step, `judge` step, `scrub.bsh`, `publish-scratch` with PUBLISH=scratch) — never copies. Three seats (owner, admin, contractor), each its own HOME/account scope; the gate's existing fakes for the hub and owners (cloudboxfake) and the seat-host verifier; the gate's existing headless stand-in harness (the one the dispatch case starts; do not write another) wired per the seats row; the controlled model stub. Flow: admin's request over circle chat -> contractor's director dispatches the stand-in -> stand-in applies the change -> owner's approval through the owner seat's genie under the owner's delegation -> admin loads the sheet -> R3 `judge` (both contracts, 38 + 7 PASS) -> result row -> scrub -> publish-scratch. Every stage PASS by name in the evidence.
2. `three-host` (three sandboxes standing for the three hosts, one seat and one account scope each), sharing only a throwaway local Git store as circle storage: contractor's sandbox seats its steward (fake person) and its director dispatches; owner's sandbox approves through its genie under the fake owner's delegation; same R3 files and judge.

Evidence states in words which layer is faked (hub, owner authorize, harness launch) and that the real run is the first to exercise it. A change to any R3 file reruns the rehearsal. The seats `rehearsal` row's harness field points at the gate's stand-in (adjust seats.yaml in agent-bench if needed, with the reason). The answer-key patch stays in bashy tests; the stand-in may use it (it is the gate's stand-in), the pack never does.

Acceptance: both workflows green in the container lane on the Linux gate host at the delivered heads (manager runs it); existing seven workflows unchanged and green; `go test ./tests/starter-gate-e2e/...` (launcher tests) pass. No product code change; no new runner. Dev box: no agentos e2e tests except with HOME=$(mktemp -d) BASHY_HOME=$(mktemp -d) (todo 4d45f9f5).

## Owner requirement, 2026-12-05 (via the director): three business cases as seats rows

Folded into R2i (the worker had just started). One workflow, three seat
configurations as data, no new workflow code per case:

- Rows in the same seats file: `solo` (owner only; the owner has the outpost
  and acts as the admin), `owner-admin` (no contractor), `aoc` (admin, owner,
  contractor; what the gate runs today). Required: solo and aoc; owner-admin
  preferred (only if it costs no more than a row and a rerun).
- Who asks: the admin when the row has one, else the owner. Who shapes: the
  contractor's seat when the row has one, else the owner's own seat (its
  director dispatches the owner's harness). Who approves: always the owner,
  through the owner seat's genie under the owner's delegation.
- Solo: the same seat asks, shapes and approves; the approval stays a distinct
  recorded step, and the `no-owner-delegation` negative must still fail there.
- Same starter, same price request, same judge for every row. A stage that
  needs a branch for a missing seat reads it from the row.
- If a case cannot run because the product does not support it (for example
  the owner's own seat dispatching to itself), stop at that stage and report
  it by name: a finding for the owner, not something to work round.

## Manager send-back 1, 2026-12-05 (03:50 PST): narrow to `recipe` on the existing seated flow

Run 245 delivered input helpers only (bashy `b0232498`, agent-bench `d0277f1`,
kept on branch `s794-r2i` in both repos; build on them). No workflow ran. The
continuity note planned new per-OS-scope transport: that is out of scope.

Narrowed scope for this story:

- `recipe` IS the existing seated workflow (the one the landing passed in the
  container: same container, same seat isolation, same fakes, same stand-in),
  parameterised by the seats row and the pack. No new transport, no new
  per-seat sandboxing. Changes: the admin's request text comes from the pack's
  `request` step; after `after_change`, run the pack's `judge` step (38 + 7
  PASS); then the pack's `scrub.bsh` and `publish-scratch` (PUBLISH=scratch)
  over the run's action record; evidence carries the fake-layer disclosure.
- Seats rows as data, one container workflow per row: `recipe-aoc`,
  `recipe-solo`, `recipe-owner-admin` (per the owner requirement above).
  Stop and report by name if the product cannot run a row.
- `three-host` moves to a separate story after `recipe` is green.
- Done = the launcher lists the new workflows, `go test
  ./tests/starter-gate-e2e/...` passes, the seven existing workflows are
  unchanged; the manager runs the container lane.

## Manager send-back 2, 2026-12-05: two row fixes before the one allowed run

The lane failed 3 of 3 (attempt 3: aoc at judge, `bashy jq` adapter not
staged; solo and owner-admin at request, chat to the owner's own principal
refused). The owner allowed ONE more run after these fixes. Build on branch
`s794-r2i` (bashy 4b939b1d: git-scm, jq, mktemp adapters now staged).

Adapter audit (candidate tree, every verb the pack's steps call): cat, grep,
mkdir, mv, rm in-process; dag, conform yoke adapters (staged); git-scm
toolchain adapter (staged 843d4cfc); jq, mktemp optional adapters (staged
4b939b1d).

1. `recipe-solo` runs the shipped shape path, no chat to self, no director:
   the owner (seat c) runs `bashy shape wish "<request>"` on the app; the
   shaping delegate (`yoke/pkg/shape` `BashyDelegate`: headless `bashy
   delegate` pinned to one tool:model) runs the gate's existing stand-in,
   wired exactly as the dispatch case wires it (`bashy tools set codex --set
   cli.binary=<stand-in>`); then the candidate's verify and preview, the
   owner's approval (the gate's existing approval stage), admin_load, judge,
   result, scrub, publish. Stage names by what they are. If `bashy shape
   wish` cannot run the stand-in for an owner, stop and report by name; do not
   work round it.
2. `recipe-owner-admin`: the admin (seat a) asks the owner's seat (seat c)
   by circle chat; the owner's seat director dispatches the owner's harness.
   No contractor principal is addressed in that row.
3. `recipe-aoc` unchanged. `recipe-solo-no-owner-delegation` must still fail
   at the owner's approval with the delegation refusal.
4. Launcher order unchanged (solo, solo negative, aoc, owner-admin, then the
   established seven). Launcher unit tests pass. The manager runs the lane.

## Worker 249 delivery — send-back 2

Candidate: bashy `f06c66ac` on the supplied `4b939b1d` base; agent-bench
`44d95b0` (the supplied seats rows, unchanged by this worker).

Solo now selects `harness_tools` and `shape_wish`, with no circle request,
director, steward or harness-question stages. The owner registers the CLI
source and invokes the shipped `shape wish` command pinned to the row's
adapter/model. The existing stand-in patches the delegate's candidate cwd;
that output enters the existing verify/preview and distinct owner-genie
approval stages, including the no-owner-delegation mutation. A failure in
that shipped path stops at `shape_wish`; there is no fallback dispatcher.
The solo catalog uses the owner's default catalog directory because the
production delegate intentionally does not inherit BASHY_FLEET_DIR.

Owner-admin explicitly routes the request from admin a to owner c. Missing
roles still share the existing seated-flow owner object, initialized at c so
its HOME and account name remain the owner seat. The seven established
workflows retain their setup order, stage sequence and launcher order.
Launcher validation requires solo's shape/verification/approval evidence
and rejects director-stage evidence for solo.

Validation: `go test ./tests/starter-gate-e2e/... -count=1` PASS with fresh
HOME and BASHY_HOME; gate, container and recipe test packages passed, harness
and seat-host packages compiled (no unit tests). `git diff --check` PASS.
This is launcher/input validation, not a container workflow verdict.
The manager's one allowed Linux container run remains unspent and required
for acceptance, including recipe rows, the solo negative and established
seven. No product code or runner added. No push performed.
