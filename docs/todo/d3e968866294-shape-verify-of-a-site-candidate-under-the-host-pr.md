---
id: d3e968866294
kind: bug
title: 'shape verify of a site candidate under the host principal fails its build check: bashy exits 126 ''retained released control plane unavailable for this selected image'' (starter-gate visitor_triage_candidate on rc.51)'
seq: 4048
status: todo
priority: p0
labels:
    - release
    - linux
created: 2026-12-11T04:01:47.876169Z
sprint: 832
sprint_id: 4225137f-3c67-57cd-a679-1699688b4076
sprint_title: Fix all known bugs and cut bashy/outpost rc.50 + cloudbox train (no features)
---

Found by the Sprint 832 S7 classification (story b0e7c781) on the rc.51 candidate: bashy be342b93, yoke 218f93fc, ycode e0d10ef.

**Symptom.** In the starter-gate container lane, `recipe-visitor-aoc` fails at `visitor_triage_candidate` (`visitor_test.go:418`). The candidate verdict is "build failed". The verifier's evidence (captured with a diagnosis-only dump in the gate copy, never committed) says:

    checks: [{"name": "build", "status": "fail",
      "detail": "program check exited 126 (): bashy: retained released control plane unavailable for this selected image"}]
    binding.principal: host, verifier: shape-verify/3+be342b93

The site app is registered with `shaping.build = bashy go build -o {output} ./cmd/riverside`. Before be342b93 (26dc9d08) this layer was hidden, because the verifier refused the relative test checker first.

**Where.** The message comes from `internal/agentos/shape_slot.go:126-130`, in `maybeRunShapedBashy`. It is printed when the call counts as released control (`shapeReleasedControl`), the executable is a pinned entry or a shape-slot owned image, and no retained `bashy` release is found. bashy then exits 126.

`bashy go build` itself is not released control (`args[1]="go"`). The suspected trigger is a nested re-entry: the go front door runs its adapter as `bashy <adapter>.bsh`, and a `.bsh` entry counts as released control. That would hit this path while the verifier runs the check under the host principal's selected image.

The owner-path verify of the same argv passes (`recipe-solo` / `verify_preview` PASS), so the failure is specific to host-principal (site) verification.

**Class.** Product defect. It is not an rc.50 regression as far as measured, because the row was never reached on rc.49 or rc.50. It blocks the S7 starter-gate main rows on rc.51.

**Evidence (gate host):**
- `/srv/s832-rc51/startergate.log`: full lane, recipe-visitor-aoc FAIL "build failed".
- `/srv/s832-bis/diag/ev.json.recipe-visitor-aoc.json.verify-evidence`: verifier evidence with the 126 detail.

**Next step (for the owner of the fix).** Reproduce `shape verify` of a site candidate under the host principal on Linux. Confirm which nested `bashy` call exits 126: run the check with an exec trace, or print its argv in that branch. Decide whether the verifier should hand the check the retained released bashy, or whether a front-door adapter re-entry should not count as released control.
