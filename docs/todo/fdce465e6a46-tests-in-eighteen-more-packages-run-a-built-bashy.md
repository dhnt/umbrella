---
id: fdce465e6a46
kind: task
title: Tests in eighteen more packages run a built bashy with the real home (follow-up to 4d45f9f5)
seq: 3681
status: todo
priority: p2
labels:
    - tests
created: 2026-12-05T11:35:15.017206Z
---

Follow-up from todo 4d45f9f5 (2026-12-05). The 4d45f9f5 fix gave internal/agentos, cmd/bashy and yoke pkg/ask an isolated home through TestMain (yoke pkg/testenv.IsolateHome, which also exports BASHY_TEST_FORBIDDEN_HOME). The packages below still run a test-built bashy with the account's real home and are out of that change. The product guard now keeps them from moving the bashy source checkout (an unstamped branch build is refused). They can still write any other state under the real home that the commands they run touch: the decisions journal, the message board and inbox stores, todo and sprint stores, adapter and tool caches, shims and config under $HOME. They do not carry BASHY_TEST_FORBIDDEN_HOME, so the loud write guard does not fire for them.

Inherit both HOME and BASHY_HOME (everything above, under the real ~/.bashy and ~):
- examples/api-rods, examples/backup-pull, examples/cast, examples/chrome, examples/clip, examples/shape-feed, examples/trove, examples/vendor-recheck
- tests/starter-gate-e2e (app build and judge commands). This is Sprint 794's gate: tell the Sprint 794 manager before anyone edits it.
- yoke pkg/artifact (the fixed-point runner)

Isolate BASHY_HOME but inherit HOME (no ~/.bashy writes; still HOME-relative state such as ~/.config, ~/.cache, ~/.local and shims):
- examples/apps, examples/defaults, examples/film, examples/oss-rods, examples/service-door, examples/triage, examples/workflow

Set a fixture HOME but inherit an exported BASHY_HOME (writes into the real bashy home when the caller has exported BASHY_HOME, as weave workers and managers often do):
- examples/onboard, examples/satellite-member, examples/satellite-provision

Eighteen packages is a sweep: it needs its own short plan (the mass-change rule) before code. The likely shape is one TestMain per package calling testenv.IsolateHome, checked by the same gate-host reproduction (throwaway home, watcher on the source checkout, plus a diff of the fake home after the run).

## Same class: throwaway homes left on the dev box (2026-12-05)

Test and verify commands that set HOME to a fresh temp directory without
keeping the real GOMODCACHE and GOCACHE left one Go module and build cache
(about 2 GB) per run under the per-user temp directory, and nothing removed
them; the dev box disk reached 100 percent. Rule for every brief and verify
command until the isolation here lands everywhere: a throwaway home keeps the
real GOMODCACHE and GOCACHE (`GOMODCACHE=$(go env GOMODCACHE) GOCACHE=$(go env
GOCACHE)`) and is removed in the same command that created it. The packages
fixed under 4d45f9f5 (internal/agentos, cmd/bashy, yoke pkg/ask) isolate in
TestMain through yoke pkg/testenv, which keeps the Go caches; this todo's
packages should reuse it.

## More instances (2026-12-05)

- Windows: bashy internal/agentos TestInstallAgentMCPCodexFileRoundTrip sets only HOME, but on Windows the codex config path comes from USERPROFILE, so a run on the Windows test host (2026-10-27) wrote its seed `[model]\nname = "o3"` into the real %USERPROFILE%\.codex\config.toml, which broke codex there ("invalid type: map, expected a string") until it was repaired (backup kept). The package TestMain isolation from 4d45f9f5 (yoke pkg/testenv IsolateHome also sets USERPROFILE) now covers this test; tests that set HOME alone should also set USERPROFILE.
- Codex workers cannot remove their throwaway homes: the codex sandbox refuses `rm -rf`, so the "remove it in the same command" rule cannot be followed by those workers and their temp homes accumulate.
