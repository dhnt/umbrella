---
id: 4d45f9f55d3f
kind: bug
title: A test-built bashy repoints the host's source checkout to its own commit
seq: 3677
status: done
priority: p1
labels:
    - src
created: 2026-12-05T10:49:33.645322Z
closed: 2026-12-05T15:36:09.82938Z
---

Found in Sprint 794 (2026-12-05). The host source checkout (account bashy src dir, branch pristine) moved from 72b55c45 to 7744aef9, an unmerged R6b worker commit, during the R6b weave run: between the worker's commit and its next bashy call it ran only 'go test ./yoke/pkg/meet -run Director' and 'go test ./bashy/internal/agentos -run Director|StewardSupervise|MCP'. Mechanism: refreshSrcPin (internal/agentos/src_refresh.go) upgrades the checkout to src.ReleaseCommit(), which falls back to the binary's vcs.revision; several agentos tests 'go build ./cmd/bashy' with VCS stamping (acp_frontdoor_test.go, commands_e2e_test.go, others) and any one run without an isolated HOME/BASHY_HOME treats a worktree commit as a release and moves the host checkout forward (descendant check passes). Afterwards the released binary refused to refresh (not a descendant) and the installed bashy lacked 'bashy meet director'. Fix where the cause lives: only refresh for a stamped release build (or when the commit is reachable from origin main), and make the bashy-building test helpers set an isolated BASHY_HOME. Exact test not yet pinned down.

Cause (2026-12-05, former Sprint 791 manager): the move needs a VCS-stamped bashy built from a branch commit and run with the account's real HOME/BASHY_HOME. The worker's own runs could not have done it (its HEAD was a rebased commit, not 7744aef9; go test binaries carry no VCS stamp); the binary was built while HEAD was exactly 7744aef9 (the R6 and R2 workspaces checked it out). Reproduced on the gate host in the official build container under a throwaway HOME (pristine at bashy main bb627c8a, work tree one commit ahead, 126 candidate tests run one at a time with a watcher): exactly one move, during TestRepairHermeticStrippedPathRunsThroughBashyRuntime (repairprofile_test.go builds ./cmd/bashy and runs it with the inherited environment). The change that turned it red is bashy 43a73a0b (2026-12-01, refresh the source checkout to the running release); it combined with the release-commit fallback to vcs.revision (yoke c189a09f) and e2e helpers that run a stamped bashy with the real environment (bashy f2a37d07). Classification: product defect (a development build treated as a release) plus test defect (no isolated home). Fix: weave run 242.

Fix (weave run 242; yoke dfdffa49, bashy s4d45-home-guard): the source refresh moves the checkout only for a stamped release build, an explicit BASHY_SRC_COMMIT, or a commit reachable from the checkout's local origin default branch; anything else is left alone with the reason and `bashy src upgrade bashy <commit>`. Accepted limitation (director, 2026-12-05): a development build whose commit is newer than the checkout's last fetch is refused until the next fetch, with that command; no worse than before 43a73a0b. Test isolation: agentos, cmd/bashy and yoke ask TestMain use yoke pkg/testenv.IsolateHome; the decisions journal and the source refresh refuse writes under BASHY_TEST_FORBIDDEN_HOME. Remaining packages: todo fdce465e.
