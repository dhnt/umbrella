---
id: 0246a8162a02
kind: task
title: 'yoke local module proxy (pkg/gomod/proxy.go, mod proxy publish) publishes public nested modules (e.g. github.com/qiangli/yoke/pkg/core, pkg/provider @69b7ac6f) with zips that omit the repository-root LICENSE the go command adds for a module without its own, so h1 hashes differ from proxy.golang.org/sum.golang.org (VufpcqY... vs SEHKSN... for pkg/core). Consequences seen 2026-12-01: a worker''s go.sum recorded the local hashes (bashy 27809c8b), and the gate host''s module cache was polluted, giving ''checksum mismatch SECURITY ERROR'' in adapter builds. Fix: never publish a path the checksum database covers (only LocalModulePrefix), or build the zip exactly as cmd/go does (include the root LICENSE); add a test comparing a published nested module''s h1 with modzip from the VCS.'
seq: 3440
status: done
priority: p1
created: 2026-12-01T23:24:39.132584Z
assignee: codex-gpt6.2-astra
sprint: 778
sprint_id: 3c04791c-d277-548f-b96d-58978ee07db5
sprint_title: 'Critical carry-over from 770/771: share apps (A/O/C), outpost install/upgrade for the always-on steward, module-proxy integrity'
closed: 2026-12-03T08:18:46.394375Z
closed_by: claude-opus5.5-s778
---

## Manager brief (Sprint 778, 2026-12-02)

Approach (owner-approved): build the published zip exactly as cmd/go does, so local h1 hashes equal
proxy.golang.org/sum.golang.org. In cmd/go, a module in a subdirectory with no LICENSE of its own gets
the repository-root LICENSE added to its zip (modfetch coderepo). Do the same in yoke
`pkg/gomod/proxy.go` `Publish` (both the pseudo-version path from the commit tree and the explicit
version path from the working copy). Keep every other behavior.

Tests (yoke `pkg/gomod`):
1. A nested module without its own LICENSE in a temp git repo with a root LICENSE: the published zip
   contains `LICENSE` with the root content, and its h1 equals the h1 of a zip built with
   `modzip.CreateFromVCS` plus that LICENSE (the cmd/go rule).
2. A nested module with its own LICENSE keeps its own (root LICENSE not added).
3. Regression: the existing proxy tests stay green.

Work in the yoke submodule on a branch off yoke origin/main; commits carry Sprint/Story/Story-ID trailers.
Venue: targeted unit tests only on this machine (`go test ./pkg/gomod/`); no full suites. Do not bump
pins; the manager bumps bashy and umbrella after merge.
