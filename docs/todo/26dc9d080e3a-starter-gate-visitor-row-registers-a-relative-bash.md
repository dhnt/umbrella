---
id: 26dc9d080e3a
kind: test
title: starter-gate visitor row registers a relative bashy as its non-Go shaping gate; the verifier refuses it (visitor_triage_candidate red, pre-existing since rc.49)
seq: 4047
status: done
priority: p1
labels:
    - release
created: 2026-12-11T03:00:08.020239Z
assignee: claude-opus5.5-s832
sprint: 832
sprint_id: 4225137f-3c67-57cd-a679-1699688b4076
sprint_title: Fix all known bugs and cut bashy/outpost rc.50 + cloudbox train (no features)
closed: 2026-12-11T05:00:46.380311Z
closed_by: claude-opus5.5-s832
---

Pre-existing test defect, found by the Sprint 832 S7 classification (story b0e7c781). It is not an rc.50 regression; on rc.49 the row was masked because the run stopped earlier at visitor_question.

**Symptom.** starter-gate `recipe-visitor-aoc` fails at `visitor_triage_candidate` (`visitor_test.go:418`, "verify the triaged candidate: exit status 1"). The candidate verdict detail is:

    "non-Go shaping gate must be a fixed checker executable outside the candidate"

**Root cause (test defect).** `tests/starter-gate-e2e/visitor_test.go:121-125` (bashy e5cf456d, 2026-12-05) registers the site app with a relative non-Go shaping gate:

    shaping.test = ["bashy", "dag", "-f", "<spec>/dag.md", "test"]

yoke's verifier refuses that by design: `pkg/shape/verify/program_go.go:210`, `programBaselineChecks`, from yoke 06d844da on 2026-11-05. A non-Go gate must be an absolute checker executable outside the candidate. Both commits are in rc.49 (bashy 92fb232f, yoke 131464e7).

The "unknown command prices" contract details in the same log are the expected before-change failures. They are not this cause.

**Evidence (gate host, Linux container lane):**
- bashy main 38f423ec with yoke ef5adc91: FAIL, same detail.
- bashy rc.50 dda01aeb: FAIL, same detail.
- bashy 5ec8b72f^ (d1e71c86) with 0af4f700 cherry-picked: FAIL, same detail. So the host owner-line work (5ec8b72f / 9b3d9d30) is not the cause.
- rc.49 (92fb232f): the row is not reached.

**Fix direction (test).** Register the gate with an absolute trusted checker, for example the gate's own built bashy (`filepath.Join(g.bin, executable("bashy"))`), so that it is a fixed executable outside the candidate. Then rerun `STARTER_GATE_ONLY=recipe-visitor-aoc`. Do not relax the verifier policy.
