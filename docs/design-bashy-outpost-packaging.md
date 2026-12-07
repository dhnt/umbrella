# bashy and outpost packaging: one download, two binaries

Design note, 2026-12-06. Records an inspection of how bashy and outpost are
packaged, and the advice that follows: keep one download with two binaries, and
do not merge them into one binary. No code changed.

## Decision

- **One download: keep.** It is what ships today.
- **One binary: no.** bashy execs outpost and never links it.
- **Supervisor: built-in subcommands**, one in each binary. No third binary.
- **System tray: a separate optional binary, not in the download.**

## What ships today

| Piece | Form | In the release archive |
|---|---|---|
| `bashy` | binary | yes |
| `bash`, `sh` | shell entry points | yes |
| `outpost` | binary, dormant until registered | yes |
| `outpost supervisord` | subcommand of `outpost` | (part of `outpost`) |
| `bashy supervisord` | subcommand of `bashy` | (part of `bashy`) |
| `bashy-tray` | binary from its own Go module | no |

Evidence, by file:

- The archive roles are `bashy`, `outpost`, `bash`, `sh`
  (`bashy/scripts/dist_package.py`, `ROLES`). One installer, one
  `checksums.txt`, one version tag cover all four.
- Outpost's own release workflow is marked legacy recovery only; product
  releases are built in the bashy repository
  (`outpost/.github/workflows/release.yml`).
- bashy finds and execs the outpost binary without linking it
  (`yoke/external/meshagent`). `go list -deps ./cmd/bashy` with `GOWORK=off`
  lists no outpost package; outpost is in bashy's `go.mod` only as a `tool`
  directive.
- outpost resolves bashy as a sibling executable and, when bashy is missing,
  fetches the release with its own tag (`outpost/cmd/outpost/bashy.go`).

## Why one download

- One consent and one verification step at install; no second fetch.
- It installs offline.
- Both binaries come from one frozen set of sources under one tag, so there is
  no version skew to manage.
- A dormant outpost costs nothing at run time. A person who never shares a
  machine never starts it; one who does runs `outpost register` with nothing
  more to download.

## Why not one binary

- **Lifecycles differ.** outpost is a boot service with its own upgrade,
  rollback and never-older guard. Merged, every shell update would restart the
  tunnel, and a daemon rollback would roll back the person's shell. On Windows
  the running service would hold the shell executable open against
  replacement.
- **Trust surfaces differ.** outpost links 598 packages that bashy does not,
  among them libp2p, frp, QUIC, pion, the Kubernetes informers and
  virtual-kubelet. One binary would put that code behind every `sh -c`, into
  the shell's SBOM and licence gate, and into the POSIX certification subject.
- **Dependency graphs would have to become one.** Each module carries its own
  `replace` set, and bashy's `go.mod` already documents a conflict that appears
  only in workspace builds. One binary means one resolved graph, so every
  outpost pin move would need a bashy gate run.
- **It would undo a tested rule.** Exec, never link, is the same discipline as
  `bashy podman` and `bashy kubectl`.

## The cost of two binaries

Size is the one thing a merge would recover. On a macOS arm64 dev box the
installed pair is about 250 MB and 218 MB; the rc.47 archives are 165 to 215 MB
compressed. The two binaries share 1,483 packages, 71% of outpost's 2,081, so
one binary might save 100 MB or more on disk. That figure is an estimate from
package overlap; no merged build was made.

If size becomes a problem, the cheaper step is to leave outpost out of the
default archive and let the existing on-demand fetch bring it at the first
`bashy sphere` or `bashy login`. That gives up the offline, single-consent
install, so it is not recommended now.

## Supervisor: two subcommands, no extra binary

"supervisord" is two commands with two different jobs, each built into a binary
that is already in the download.

- **`outpost supervisord` is init.** `outpost service install` registers it
  with launchd, systemd or Task Scheduler. It keeps exactly two children alive:
  `outpost start` (the daemon) and `bashy supervisord`. It never watches an
  individual service (`outpost/cmd/outpost/supervisord.go`).
- **`bashy supervisord` is the service monitor.** It keeps every enabled
  `bashy service` unit in its desired state: restart with backoff, health,
  stop signals (`bashy/internal/agentos/supervisord.go`).

Neither is a registered command in the `bashy commands add` sense. Both are
compiled in, so they exist as soon as the archive is unpacked. Only the OS
service entry is created after installation, and only when the person asks for
the boot service.

## System tray: separate, optional, not shipped

`bashy-tray` is a helper built from its own Go module, `bashy/examples/tray`.

- It is not linked into `bashy` and is not one of the archive roles.
- It needs cgo and the platform's webview, which is why it stays outside the
  pure-Go release build.
- It is reached in two ways. The adapter `examples/tray/tray.bsh` builds the
  module into the adapter cache on first use and execs it; this is the
  registered-command path. Or the binary is built once and placed on `PATH`.
- `onboard tray` runs `bashy-tray install`, which sets login autostart. When
  the binary is absent the step says so and is skipped.
- The tray only watches. It never starts, stops or restarts outpost or a
  service unit; that belongs to the supervisor.

On the dev box inspected, `bashy tray` was not a registered command while a
`bashy-tray` binary was on `PATH`. Whether a fresh install registers the tray
adapter by default was not checked.

## Not verified

- No release archive was downloaded and unpacked. Its contents are as stated by
  the packaging script and both READMEs.
- The size saving of a merged binary is an estimate.
