---
id: 8d30c1f8dcba
kind: enhancement
title: 'Go fence: a skill-script''s Go section is built into a fresh temporary binary on every call; cache the built binary by content digest'
seq: 3533
status: todo
priority: p1
created: 2026-12-04T01:53:05.617691Z
---

Reported by the Sprint 781 B18 worker from reading the runtime (sh polyglot go.go), 2026-12-03; verify first by timing two consecutive calls of a Go-fence skill (for example 'bashy apps list --json' from a scratch home) and reading the build path. Measured on the dev box: about 6 seconds for a cold first call of the apps skill. If each call rebuilds and links (even with a warm Go build cache), every bashy apps and bashy toolbox call pays it, and through the vendor gateway a call competes with a 25 second live-route limit. Wanted: the built binary is kept in the adapter cache keyed by the digest of the fence source, its module files and the toolchain version, verified before reuse, bounded in size, and rebuilt when any input changes; a second call does not invoke the Go toolchain. This also makes compile-at-registration meaningful (B18 left it out for this reason). Engine change (sh polyglot), so it needs its own review. Also recorded here, a separate pre-existing finding from the same run: 'bashy check --agent --script examples/apps/apps.bsh' exits 1 with BASHY0001 at a Go-fence line ('a command can only contain words and redirects; encountered ('), so bashy check does not understand a Go fence in a .bsh file.
