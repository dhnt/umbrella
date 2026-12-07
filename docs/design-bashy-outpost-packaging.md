# bashy and outpost packaging: one download, two binaries

Design note, 2026-12-06. Records an inspection of how bashy and outpost are
packaged, and the advice that follows: keep one download with two binaries, and
do not merge them into one binary. No code changed.

## Decision

- **One download: keep.** It is what ships today.
- **One binary: no.** bashy execs outpost and never links it.
- **Supervisor: built-in subcommands**, one in each binary. No third binary.
- **System tray: a separate optional binary, not in the download.** It is a
  default registered command, built on first use (`bashy tray install`,
  Sprint 805).
- **Updates: bashy updates itself; outpost does not.** `bashy self update`
  replaces `bashy`, `bash` and `sh` only. Outpost versions are rolled out by
  the hosted plane for compatibility (owner, 2026-12-06).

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

## How a command reaches a machine

An agent that asks "is X there after install?" needs to know which of five
layers X is in. Only the first three are certain on every install.

| Layer | Present when | Examples |
|---|---|---|
| 1. Binary in the archive | the archive is unpacked | `bashy`, `bash`, `sh`, `outpost` |
| 2. Compiled-in subcommand | layer 1 | `bashy supervisord`, `outpost supervisord`, `bashy service`, `bashy self install` |
| 3. Adapted verb | layer 1; the Bash# adapter script is embedded in `bashy` | `jq`, `tar`, `tree`, `podman` (`adaptedVerbs` in `bashy/internal/agentos/adapter_dispatch.go`) |
| 4. Default registered command | the first `bashy self install` reached the network | `onboard`, `outpost-profile`, `apps`, `tray` (since Sprint 805) |
| 5. Example that is not a default | someone builds or registers it | `klatch`, `calendar` |

Notes on the layers:

- **Layer 3.** An adapter backed by its own Go module is built on first use.
  On a binary-only install bashy first fetches its release-pinned source tree
  (`resolveAdapterScript`), so the first run of such a verb needs the network.
- **Layer 4.** On a first install `bashy self install` fetches the source pin
  and runs `examples/defaults/bashy-defaults.bsh apply`, which registers every
  name in its `DEFAULT_COMMANDS` list with `bashy commands add`. The step is
  best effort: offline, or with `--no-defaults`, the install succeeds without
  them and prints the command to run later. `bashy-defaults status` shows what
  is registered. An upgrade leaves an existing setup alone; `bashy-defaults
  merge --upgrade` adds what is new.
- **Layer 5.** Each has its own `register.sh` or is run by path from the
  source pin. Nothing registers it for the person.

## System tray: separate, optional, built on first use

`bashy-tray` is a helper built from its own Go module, `bashy/examples/tray`.

- It is not linked into `bashy` and is not in the archive.
- It needs cgo and the platform's webview, which is why it stays outside the
  pure-Go release build.
- The tray only watches. It never starts, stops or restarts outpost or a
  service unit; that belongs to the supervisor.

### Gap found, and its fix

At the inspection no command in the stack put the tray on a machine: `tray`
was in no command list, the embedded adapter was reachable only by path, and
`onboard tray` skipped with a message that named no command (bashy todo
`4c70d86ca998`).

Sprint 805 (bashy `17e2bf75`) closed it. `tray` is a default registered
command: registering costs nothing at install, and `bashy tray install`
builds the tray on first use and starts it at login. A failed build names the
kb page with the per-OS prerequisites. `onboard` still never builds the tray
by itself; when it is absent, it names `bashy tray install`. Agents recommend
the tray once a person runs outpost day to day and do not install it unasked.

A release that predates Sprint 805 still has the gap.

## Updating: bashy by itself, outpost by rollout

Added by Sprint 805 (bashy `77d8c5e7`); design and the survey of other tools
are in `sprint-805-master-execution-plan.md`.

- `bashy self update` installs the latest release of `bashy`, `bash` and `sh`
  from the verified archive. It never installs or restarts outpost.
- Once a day, on the first front-door bashy command, a detached check asks
  GitHub for the latest release. A newer one produces one stderr reminder a
  day. Modes: `off`, `notify`, `fetch` (download and verify ahead; the
  default since Sprint 806).
- `bashy self install` remains the paired install for a new machine.
- Not built: automatic install (bashy todo `334a8f4c8c9f`).

## When something is missing or broken

Added by Sprint 806 (`sprint-806-master-execution-plan.md`). A default
command whose script is gone repairs itself on its next call. For everything
else `bashy self heal check` gives one row per item with the cause and the
next command, and `bashy self heal fix` runs the safe repairs. The shipped kb
page `bashy-as-a-tool-install-update-use-diagnose-go-further` maps install,
update, use, diagnosis, the four parts of the stack and where to get help.

## Checked on 2026-12-06

- The rc.47 macOS arm64 archive was downloaded, matched against
  `checksums.txt`, and listed. It holds exactly `bashy`, `bash`, `sh`,
  `outpost`, `README.md`, `LICENSE` and `LICENSE.outpost`.
- No tray asset and no OS package (`.deb`, `.rpm`, `.pkg`, `.msi`) is among the
  rc.47 release assets.
- The default command list and the adapted verb table were read at source, and
  `bashy tray` was run on a host with defaults applied.

## Not verified

- The size saving of a merged binary is an estimate; no merged build was made.
- The other OS archives were not unpacked. The packaging script builds every
  platform from the same role list.
- The tray adapter was not built on this pass, so the cgo build itself was not
  re-tested.
