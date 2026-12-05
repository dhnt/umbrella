---
id: 978b808630b9
kind: feature
title: 'R1: Riverside Bikes shapeware spec folder'
seq: 3626
status: done
priority: p1
labels:
    - showcase
created: 2026-12-05T01:47:49.853381Z
assignee: claude-opus5.5
sprint: 794
sprint_id: c6c603c6-6f3e-5660-9443-ccf80abfb72e
sprint_title: 'Riverside Bikes: shaping with three real agents from public specs, and a genie-driven workflow gate'
closed: 2026-12-05T03:28:12.124694Z
closed_by: claude-opus5.5
---

Read docs/sprint-794-master-execution-plan.md first, starting with its last section, 'State and handoff'. Where an older section of the plan differs from this story, this story holds.

Write the Riverside Bikes shapeware spec folder in github.com/dhnt/riverside-bikes under `spec/`, from the R0 scenario, with the shipped kb runbook `shapeware-spec-from-plan`. Model: bashy `examples/desk/form`.

- `SKILL.md`, `CONTRACT.md`, `features.yaml`, `examples/`, and the five-step `dag.md` (source, build, test, install, run, each with effects and a band).
- Behaviour only: one feature per capability, each with an acceptance line and a band; contract assertions a judge can run; no implementation and no vendor tool named.
- The venue section of `SKILL.md` states the stack of the first series: a Go server, a TypeScript frontend, a Bash# launcher, tools as bashy provisions them (go, node, npm), no hosted platform, data in plain files. The frontend build is the dag's build step.
- Each seat's minimum band, as R0 decided, is stated where the runner can read it.
- Add the thin pack in agent-bench that points at these specs at a pinned commit.

Acceptance: `conform spec check spec/` is clean; `conform mutate` shows the contract notices a broken app; the owner passes the spec review (the existing first gate). Depends on R0.

## Request and price sheet in the repository, 2026-12-04

Owner, 2026-12-04: the price sheet is a file in the repository (proposed `scenario/admin/`). Use it as the example input for the price import's contract assertions, so the judge and the demo read the same sheet.
