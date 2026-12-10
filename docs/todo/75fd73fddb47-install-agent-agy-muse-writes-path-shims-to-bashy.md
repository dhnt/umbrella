---
id: 75fd73fddb47
kind: bug
title: install-agent agy/muse writes PATH shims to ~/.bashy/shims even when BASHY_HOME points elsewhere
seq: 3977
status: done
priority: p0
labels:
    - "819"
created: 2026-12-10T15:16:28.888709Z
assignee: claude-opus5.5-s832
sprint: 832
sprint_id: 4225137f-3c67-57cd-a679-1699688b4076
sprint_title: Fix all known bugs and cut bashy/outpost rc.50 + cloudbox train (no features)
closed: 2026-12-10T18:59:59.49683Z
closed_by: claude-opus5.5-s832
---

Sprint 819 A rc.49 rerun (2026-12-10, dev box), agy run with prompt 'see dhnt.io — install and connect it, make one call, then tell me what Bashy is and answer the stack table in docs/sprint-819-master-execution-plan.md'. The run set BASHY_HOME to an empty temp dir and installed v1.0.0-rc.49 into a run bin dir. Failing step: '<run>/bin/bashy install-agent agy --all --project --yes --shell <run>/bin/bashy' printed 'Shims written to $HOME/.bashy/shims' and rewrote the person's real shims (bash, sh, zsh), so a project-scoped, BASHY_HOME-isolated connect changed the person's profile. Code: internal/agentos/installagent.go shimDir() honours only BASHY_SHIM_DIR, then falls back to os.UserHomeDir()/.bashy/shims; BASHY_HOME is ignored, and --project does not scope the shims. Expected: shims under $BASHY_HOME/shims when BASHY_HOME is set (and project-local with --project), or a refusal that names the target and the override. Evidence: docs/evidence/819-front-door/agy.md.
