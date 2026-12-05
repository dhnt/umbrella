---
id: 4d45f9f55d3f
kind: bug
title: A test-built bashy repoints the host's source checkout to its own commit
seq: 3677
status: todo
priority: p1
labels:
    - src
created: 2026-12-05T10:49:33.645322Z
---

Found in Sprint 794 (2026-12-05). The host source checkout (account bashy src dir, branch pristine) moved from 72b55c45 to 7744aef9, an unmerged R6b worker commit, during the R6b weave run: between the worker's commit and its next bashy call it ran only 'go test ./yoke/pkg/meet -run Director' and 'go test ./bashy/internal/agentos -run Director|StewardSupervise|MCP'. Mechanism: refreshSrcPin (internal/agentos/src_refresh.go) upgrades the checkout to src.ReleaseCommit(), which falls back to the binary's vcs.revision; several agentos tests 'go build ./cmd/bashy' with VCS stamping (acp_frontdoor_test.go, commands_e2e_test.go, others) and any one run without an isolated HOME/BASHY_HOME treats a worktree commit as a release and moves the host checkout forward (descendant check passes). Afterwards the released binary refused to refresh (not a descendant) and the installed bashy lacked 'bashy meet director'. Fix where the cause lives: only refresh for a stamped release build (or when the commit is reachable from origin main), and make the bashy-building test helpers set an isolated BASHY_HOME. Exact test not yet pinned down.
