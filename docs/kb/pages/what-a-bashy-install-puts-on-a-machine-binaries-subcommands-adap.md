---
id: 01a24f2b-317f-7e77-b0ff-74e8d3aa983e
seq: 39
form: page
type: fact
title: 'What a bashy install puts on a machine: binaries, subcommands, adapted verbs, default commands, examples'
description: 'The five layers a command can be in after install (archive binary, compiled-in subcommand, adapted verb, default registered command, unregistered example) — WHEN you need to know whether bashy, outpost, supervisord, the tray or any verb is present on a fresh install, why bashy and outpost are two binaries in one download, or why a command is ''not found'' (keywords: packaging, download, archive, one binary, outpost, supervisord, init, service monitor, bashy-tray, tray, bashy-defaults, DEFAULT_COMMANDS, adaptedVerbs, registered command, self install)'
tags:
    - packaging
    - install
    - outpost
    - supervisord
    - tray
status: candidate
evidence: '2026-12-06: rc.47 macOS arm64 archive checksum-verified and listed; dist_package.py ROLES, adapter_dispatch.go adaptedVerbs, bashy-defaults.bsh DEFAULT_COMMANDS and both supervisord.go files read; bashy tray run on a host with defaults. Full record: docs/design-bashy-outpost-packaging.md'
source:
    tool: claude-ebee7905
created: "2026-12-07T06:22:40Z"
---

## The short answer

One download, two binaries. The release archive holds `bashy`, `bash`, `sh`
and a dormant `outpost`, under one installer, one `checksums.txt` and one tag.
bashy execs outpost and never links it; do not propose merging them (reasons
and sizes: `docs/design-bashy-outpost-packaging.md` in the umbrella).

## Which layer is a command in

| Layer | Present when | Examples | How to check |
|---|---|---|---|
| 1. Binary in the archive | unpacked | `bashy`, `bash`, `sh`, `outpost` | `command -v NAME` |
| 2. Compiled-in subcommand | layer 1 | `bashy supervisord`, `outpost supervisord`, `bashy service` | `bashy NAME --help` |
| 3. Adapted verb (script embedded in `bashy`) | layer 1 | `jq`, `tar`, `tree`, `podman` | `bashy NAME --help` |
| 4. Default registered command | first `bashy self install` reached the network | `onboard`, `outpost-profile`, `apps` | `bashy-defaults status` |
| 5. Example that is not a default | someone built or registered it | `tray`, `klatch`, `calendar` | `bashy commands list` |

- A layer-3 verb backed by its own Go module is built on first use and may
  first fetch the release-pinned source (`bashy src fetch bashy`), so its first
  run can need the network.
- Layer 4 is best effort at install. When defaults are missing:
  `bashy src fetch bashy`, then run `examples/defaults/bashy-defaults.bsh
  apply` from the source pin with `bashy --bashsharp`. After an upgrade:
  `bashy-defaults merge --upgrade`.

## Supervisor

Two built-in subcommands, no extra binary.

- `outpost supervisord` is init. `outpost service install` registers it with
  the OS. Its only children are `outpost start` and `bashy supervisord`.
- `bashy supervisord` is the service monitor for `bashy service` units.

Never add a second monitor, and never have another process start or stop
outpost or a unit.

## Tray

`bashy-tray` is a separate cgo binary from `bashy/examples/tray`. It is not in
the archive, not a default command and not an adapted verb, so `bashy tray` is
"command not found" and `onboard tray` skips on a stock install. No stack
command installs it yet: bashy todo `4c70d86ca998`. Until that lands, the tray
exists only where it was built by hand (see the kb page
`run-the-bashy-tray-icon-prerequisites-trayyaml-and-login-autostart`).
