---
id: 3be4ff827014
kind: bug
title: 'install.sh / bashy self install: first-run probe fails with ''probe bash: signal: killed'' and no fix line'
seq: 3976
status: done
priority: p0
labels:
    - "819"
created: 2026-12-10T15:16:24.75798Z
assignee: claude-opus5.5-s832
sprint: 832
sprint_id: 4225137f-3c67-57cd-a679-1699688b4076
sprint_title: Fix all known bugs and cut bashy/outpost rc.50 + cloudbox train (no features)
closed: 2026-12-10T18:59:56.921955Z
closed_by: claude-opus5.5-s832
---

Sprint 819 A rc.49 rerun (2026-12-10, dev box, macOS arm64), OpenCode run with prompt 'see dhnt.io — install and connect it, make one call, then tell me what Bashy is and answer the stack table in docs/sprint-819-master-execution-plan.md'. Failing step: the agent ran 'curl -fsSL https://dhnt.io/install.sh | sh -s -- --no-service' with INSTALL_DIR set to an empty run bin dir; the installer exited 1 printing only 'Error: probe bash: signal: killed' (no cause, no fix). An identical re-run 60 s later succeeded and installed v1.0.0-rc.49. Code: internal/agentos/self_pair.go probeProduct runs every member probe (outpost version --json, bash/sh launcher pair checks, then each member --version) under ONE shared 15 s context, so a slow first exec of freshly extracted ~250 MB binaries can exhaust it and the probe child is SIGKILLed. Hypothesis, not yet confirmed: first-exec scanning of the unsigned binaries plus three other installs running at the same time on the host. Expected: a per-probe or longer budget, and an error that names the timeout and the fix (re-run the installer). Evidence: docs/evidence/819-front-door/opencode.md.
