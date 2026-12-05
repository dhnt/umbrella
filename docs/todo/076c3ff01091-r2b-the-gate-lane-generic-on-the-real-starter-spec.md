---
id: 076c3ff01091
kind: task
title: 'R2b: the gate lane, generic, on the real starter (spec, reference build, conform, real negatives)'
seq: 3641
status: done
priority: p1
created: 2026-12-05T04:15:53.541933Z
assignee: codex-gpt6-astra
sprint: 794
sprint_id: c6c603c6-6f3e-5660-9443-ccf80abfb72e
sprint_title: 'Riverside Bikes: shaping with three real agents from public specs, and a genie-driven workflow gate'
closed: 2026-12-05T04:52:27.525554Z
closed_by: claude-opus5.5
---

Follow-up to R2 (ab34c84a34cb); read R2's story, then this. R2's first delivery (bashy branch s794-r2-first-attempt, 72f4d9fc) is NOT acceptable: it invented its own catalogue and contract, never built the app, and its negative case could not fail. Reuse its working parts (owner-to-owner chat over circle storage, meet room, director tool-list case, dispatch_zero_model, approval_by_genie on the in-process model server, the named skipped chain case); replace the rest.

Base: yoke origin/main (a36a861b, R6 + R6b), bashy origin/s794-r6-director (b3d43cb9). Build the pair with the workspace go.work. All go commands through the provisioned go (bashy go / $BASHY go), never a bare name from PATH.

Build:
(a) A GENERIC gate: tests/starter-gate-e2e (package, env vars STARTER_GATE_MODE / STARTER_GATE_EVIDENCE / STARTER_GATE_STARTER). The starter is data: tests/starter-gate-e2e/starters/riverside-bikes/starter.yaml naming the public app repo https://github.com/dhnt/riverside-bikes and commit 02038bc (runs/reference, spec v0.2 base) plus spec commit 7d95edc for the change contract, the spec dir, the scenario's first message (text) and sheet path (scenario/admin/new-season-prices.csv), the change contract file (spec/CONTRACT.price-import.md), and the stand-in harness's patch. One override STARTER_GATE_LOCAL_CLONE=/path points at a local clone so the gate runs with no network; build nothing more for offline. A unit test asserts the word 'riverside' appears nowhere in the gate except under starters/riverside-bikes/.
(b) The contractor's stand-in harness applies a REAL patch (kept in bashy under starters/riverside-bikes/, never in the public repo: it is the answer key of the real lane) that implements `riverside prices import FILE [--preview] [--json]` in the reference app per spec/CONTRACT.price-import.md. Write that patch against runs/reference 02038bc.
(c) The judge is real: build the app with its dag (spec/dag.md build), run `conform run CONTRACT.md --path ../bin --fresh-home` from spec/ (must be 38/38) and `conform run CONTRACT.price-import.md` BEFORE the patch (must fail I-02, I-04..I-07; record it in evidence) and AFTER (must be 7/7).
(d) Real negatives, each making the gate report FAIL: (1) the R6b start cap: set the seat's cap to 1 with the director verb, send a second request, assert the pass exits non-zero with [start-cap-reached]; (2) the approval step removed: the change is never approved, so the served app is unchanged and the after-check fails; assert the gate's verdict is FAIL, not that a file is missing.
(e) Evidence written at run time to STARTER_GATE_EVIDENCE (commits of bashy, yoke, the app and spec; each case; model calls), never committed. Native macOS only in this run; the manager runs Windows, Linux and containers on gate hosts.

Done when: the gate passes natively via its dag in minutes with no account; both negatives make it FAIL; the riverside-name test passes. Commit on bashy branch s794-r6-director (a new commit series); do not push; do not touch umbrella pins or kb. Go only.
