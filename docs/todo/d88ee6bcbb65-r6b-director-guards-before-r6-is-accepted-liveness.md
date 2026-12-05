---
id: d88ee6bcbb65
kind: task
title: 'R6b: director guards before R6 is accepted (liveness, start cap, time limit, MCP parity)'
seq: 3638
status: done
priority: p1
created: 2026-12-05T03:38:55.934645Z
assignee: codex-gpt5.6-sol
sprint: 794
sprint_id: c6c603c6-6f3e-5660-9443-ccf80abfb72e
sprint_title: 'Riverside Bikes: shaping with three real agents from public specs, and a genie-driven workflow gate'
closed: 2026-12-05T04:03:57.116691Z
closed_by: claude-opus5.5
---

Continue R6 (55f6ace1ef7e). Read that story's section 'Director's rulings, 2026-12-04: before R6 is accepted' and do exactly items 1 to 5 there, plus the model-call count.

Base: in the workspace, check out yoke branch origin/s794-r6-director (9a324f65, R6's first delivery on yoke c153eee1) and bashy branch origin/s794-r6-director (7744aef9), then rebase bashy onto origin/main (2f5886a6, Sprint 791 K1 landed) and yoke onto origin/main; fix conflicts at the root. Build the pair with the workspace go.work.

Known defect to fix (item 1): bashy internal/agentos/steward_supervise.go calls pollDirectorInbox synchronously inside the liveness loop and the pass runs the harness synchronously, so a long harness turn blocks liveness. Run the pass off the loop, one in flight at a time.

Done when: yoke go test ./pkg/meet -run Director passes; bashy go test ./internal/agentos -run 'Director|StewardSupervise|MCP' passes; new tests cover liveness during a long turn, start cap, time limit, one start per message id, MCP parity, and the model-call count. Note: yoke ./pkg/atlas TestCensusCoversEveryPackage fails on bare main (todo f85bd0fc), so do not fix it here. Commit on the s794-r6-director branches in yoke and bashy; do not push; do not touch umbrella pins or kb.
