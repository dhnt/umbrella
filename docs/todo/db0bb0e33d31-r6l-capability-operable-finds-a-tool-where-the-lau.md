---
id: db0bb0e33d31
kind: task
title: 'R6l: capability.Operable finds a tool where the launcher would (configured binary, provisioned copy, then PATH)'
seq: 3672
status: done
priority: p1
created: 2026-12-05T08:29:59.734681Z
assignee: codex-gpt6-astra
sprint: 794
sprint_id: c6c603c6-6f3e-5660-9443-ccf80abfb72e
sprint_title: 'Riverside Bikes: shaping with three real agents from public specs, and a genie-driven workflow gate'
closed: 2026-12-05T08:40:10.611094Z
closed_by: claude-opus5.5
---

Product defect found on the seated container gate (manager, 2026-12-05). yoke pkg/capability Operable(tool) is only exec.LookPath(tool): it ignores the tool's configured binary (fleet Tool.CLI.Binary, set with 'bashy tools set <tool> --set cli.binary=...') and the copy bashy provisions in its cache. Callers: bashy internal/agentos steward_select.go (steward start), yoke pkg/chat/select.go:99, pkg/meet/meet.go:110 and :183, pkg/chat/coach_escalate.go:159, pkg/capability/cmd.go:104 and capability.go:295. Effect: a seat whose tool is bashy-provisioned or pointed at a configured binary is 'not installed' to its own steward, chat and meet (R4b would hit it).

Director's conditions:
1. Reuse, do not reimplement: the check calls the SAME resolution the launcher uses for that tool (pkg/chat resolveLaunch at chat.go:1136 and what it calls: fleet Tool.Binary(), bashy's provisioning, PATH). pkg/chat imports pkg/capability, so find that resolution in a lower package (e.g. pkg/agentlaunch, binmgr, core/fleet). If it is not callable from pkg/capability without an import cycle, STOP and report; do not write a second copy of the order.
2. Strictly additive: a tool found on PATH today resolves exactly as today; the only change is 'not installed' becoming found when the launcher could start it. Tests: PATH only; configured binary only; provisioned only; none; configured binary that does not exist or is not executable -> 'not installed' naming that path.
3. The 'not installed' message names where it looked and the command that installs or configures the tool.
4. Change only Operable; do not edit callers unless one does its own PATH lookup. List every caller and what you checked.
5. Run yoke go test ./pkg/capability ./pkg/chat ./pkg/meet and bashy go test ./internal/agentos -run 'Steward|Director' at the result.
Base: yoke origin/s794-land (e2c377e1), bashy origin/s794-land (894d6445), umbrella workspace with go.work. Commit in yoke on top of e2c377e1; do not push; do not touch umbrella pins or kb. Go only.
