---
id: d5cf0148d24d
kind: task
title: 'R2e: the gate runs git as bashy provisions it, never a bare git from PATH'
seq: 3668
status: done
priority: p1
created: 2026-12-05T08:01:24.818135Z
assignee: codex-gpt6-astra
sprint: 794
sprint_id: c6c603c6-6f3e-5660-9443-ccf80abfb72e
sprint_title: 'Riverside Bikes: shaping with three real agents from public specs, and a genie-driven workflow gate'
closed: 2026-12-05T11:20:05.971491Z
closed_by: claude-opus5.5
---

Found on the first container run of the seated gate (manager, 2026-12-05, Linux gate host, official image localhost/bashy-base:v1.0.0-rc.40): TestGate/build fails with 'exec: "git": executable file not found in $PATH'. The gate (bashy tests/starter-gate-e2e, setup_test.go func (g *gate) git) calls a bare git from PATH for clone, init --bare, checkout, show, rev-parse, add, commit; the official image carries no git, and the rule is: tools as bashy provisions them, never a bare name from PATH (it passed on macOS only because /usr/bin/git exists). Yoke already fixed the same for its own git use (yoke commit 'gitstore: run the git bashy provisions, not whatever is on PATH'): find that mechanism and use the same one in the gate (and in the seat-host / container launcher if they call git).
Base: bashy origin/s794-land (bc18fad8) with yoke origin/s794-land (b4a53f3e), umbrella workspace at umbrella main. Also: any other bare tool the gate execs from PATH (check exec.Command calls) gets the same treatment.
Done when: the native subset still passes on macOS via the dag, and a grep shows no exec of a bare tool name from PATH in tests/starter-gate-e2e. The container run on Linux is the manager's. Commit on top of bc18fad8; do not push; do not touch umbrella pins or kb. Go only.
