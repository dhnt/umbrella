---
id: a06182ca17d9
kind: task
title: 'rc.42 red 3 (blocks promotion): after upgrading rc.41 -> rc.42 with the documented one-liner, bashy podman/oci (and likely any of the 47 adapters moved custom/ -> optional/ in 0b3e0733) fail: the adapter rebuild needs this release''s source, the upgrade keeps the rc.41 source pin (defaults ''already set up; skipped''), src fetch refuses a checkout at another commit (message only under debug), then falls to a bare go build (''go.mod file not found''). Fix at the cause in bashy: a source checkout bashy created is refreshed to the release commit on upgrade/first use (never refuse silently); surface the refusal; add an upgrade test (install N-1, upgrade to N, run a moved adapter) to release QA. Target rc.43.'
seq: 3435
status: done
priority: p0
created: 2026-12-01T21:42:26.898354Z
assignee: claude-fable5.2
sprint: 771
sprint_id: d8f51a0f-509c-53d3-8aa1-e6be98a8a528
sprint_title: 'Vendor ranking and integration plan: identify, rank and integrate assistants and services (catalog-driven)'
closed: 2026-12-02T01:47:53.280861Z
closed_by: claude-opus5.5
---

## Brief (conductor, 2026-12-01)

Reproduce first as a user does: a clean Ubuntu 24.04 container with curl only, install rc.41 with the
documented one-liner (`--version v1.0.0-rc.41`), run `bashy podman --version`, upgrade to
`v1.0.0-rc.42-dev` with the same one-liner, run it again (fails). Fix at the cause in bashy (src pin
refresh for a checkout bashy created; the refusal surfaced instead of the bare go.mod error); never
delete a user-modified checkout silently. Add a unit test for the refresh decision and an upgrade case
to the release QA lane (N-1 -> N, a moved adapter). Work off current bashy main on branch
`fix-a06182ca-upgrade-src`; the conductor is integrating other branches into main in parallel, so keep
the change narrow. Containers and tests on the gate host (Linux lane), never the dev box.

## Delivery (claude-fable5.2, weave #97, 2026-12-01)

bashy `43a73a0b` on local branch `fix-a06182ca-upgrade-src` (off bashy main `8b909f6d`), not pushed;
the umbrella pin on `agent/weave-issue-97` names it.

**Reproduced as a user** (Linux podman gate, clean `ubuntu:24.04`, curl only, the documented one-liner):
rc.41 `bashy podman --version` prints `podman version 6.1.2`; after the one-liner to `v1.0.0-rc.42-dev`
the install says `defaults: already set up (source pin present); skipped` and the same command prints
only `go: go.mod file not found in current directory or any parent directory` / `Error: exit status 1`.
Under `BASHY_ADAPTER_DEBUG=1` the cause appears: `src: refusing ~/.bashy/src/bashy: checkout at
0665ffb3da51, want release commit 1839c5e8ceb4 (remove it to re-fetch)`.

**Root cause (product defect).** Nothing moves `~/.bashy/src/bashy` when the binary is upgraded.
`resolveAdapterScript` looks for `optional/podman/podman.bsh` in the checkout (still rc.41, where it is
`custom/podman`), asks `src.Fetch`, which refuses any checkout not at the release commit, prints that
only under the debug switch, and falls back to the embedded wrapper, which builds Go with no module
beside it. yoke already has the lossless move (`src.Upgrade`); bashy never called it. An adapter that
did not move was served silently from the previous release's source.

**Fix.** `internal/agentos/src_refresh.go`: a checkout bashy created (it has `pristine`) at another
release with a clean worktree is moved with `src.Upgrade` (local commits replayed), (a) by the installed
binary at install, `bashy self refresh-src`, and (b) before the first adapter lookup, under a lock. The
check is one small file read when the checkout is current. A checkout with uncommitted changes, with
no `pristine` branch, or whose move fails is never changed or removed; the reason and the two ways out
are printed on every run. No yoke change.

**Evidence** (go1.27.4, `GOWORK=off`):

- Unit, gate lane 2: `TestDecideSrcPinRefresh` (the decision table), `TestRefreshSrcPin*` (a real
  fetch at N-1 from a seed whose second commit moves the adapter, then refresh; local commits kept;
  uncommitted edits refused and intact; a failed move reported), `TestSelfInstallDefaults*`.
  Full `go test ./internal/agentos`: ok (561s). vet clean; Windows cross-build of `cmd/bashy` clean.
- Release QA upgrade case, new `bashy/script/bashy-release-qa-upgrade.sh` (runbook section added),
  run in clean containers on the Windows test host's WSL podman:
  - rc.41 -> the fixed build (source commit rc.42-dev `1839c5e8`): PASS, prints
    `refreshing the source checkout ... (0665ffb3da51 -> 1839c5e8ceb4)`, `podman version 6.1.2`,
    `source checkout at 1839c5e8...`.
  - rc.41 -> published `v1.0.0-rc.42-dev`: FAIL with the go.mod error, as expected (the case detects
    the defect).
  - rc.41 with an edited file in the checkout -> the fixed build: `bashy self refresh-src` exits 1 and
    `bashy podman` prints the refusal (`it has uncommitted changes`, with the commands); the edit and
    the rc.41 pin are untouched.

**Limits and remaining checks.**

- With a refused checkout the embedded wrapper still runs after the refusal line, so the go.mod line
  follows it. Stopping there would break a host whose cached adapter binary still works without source.
- A refused checkout pays a worktree status on every adapter run until it is resolved.
- A release older than the checkout (`--allow-downgrade`) is refused by `src.Upgrade` (not a
  descendant) and reported the same way; it is not auto-replaced.
- Not run: native Windows and macOS upgrade (the QA script is Linux-container only); the rc.43
  candidate itself, with `--from v1.0.0-rc.42-dev --to v1.0.0-rc.43-dev` once it is cut. An upgrade
  started by an rc.41/rc.42 `bashy self install` runs the old install code, so there the refresh
  happens on first adapter use, not at install.
- Seen, not part of this story: the rc.41 first install prints `bashy-defaults.bsh: line 242: bashy:
  command not found` / `defaults: not applied` when `~/.local/bin` is not yet on PATH.
