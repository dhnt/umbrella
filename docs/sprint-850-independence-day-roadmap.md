# Sprint 850: The Independence Day (roadmap)

Owner, 2026-12-12: "the ultimate ideal state for dhnt/bashy is when a self
contained and closed system where new apps are created/shaped without any
additional external tool (or even source) 100% independence from other
systems/packages/modules (whatever) -- 'The Independence Day'".

A tracking sprint: it holds the roadmap and one story per gap. Delivery
sprints (Sprint 227 first) take stories from it and report back here.

## Levels

| Level | Meaning | Where it stands |
|---|---|---|
| L1 no host | Nothing a host or distribution happens to have: no host shell, coreutils, git, curl, package manager, container engine or firewall tool | Sprint 227 P0: pinned engine, bashy-only host side, FROM-scratch build image |
| L2 no live network | Every input fetched once, pinned and checksummed into bashy's artifact store; builds run sealed (`--network=none`) | Sprint 227: preload works (Go and 1,764 modules); dist tools not yet in the closure |
| L3 source closure | Every input held as source that bashy rebuilds itself; no prebuilt binary from outside except the first trusted bashy | not started |

What stays outside by design: the kernel, the hardware, and the first
trusted binary. The byte-identical self-rebuild (fixed point) is how bashy
earns trust in itself; it cannot remove the first step.

## The measure

The contained self-build gate writes an inventory of every non-bashy input
(name, version, digest, level). Each release reports the count per level.
It only goes down. Sprint 227 produces the first inventory.

## External inputs today (2026-12-12) and the way out

### Building the stack

| Input | Today | Way out | Level |
|---|---|---|---|
| Host podman, iptables/nft, `/bin/sh`, coreutils, git, curl | removed in Sprint 227 | done | L1 |
| apt and the Ubuntu base image | removed in Sprint 227 (FROM scratch) | done | L1 |
| podman-static (podman, crun, conmon, netavark, aardvark-dns) | pinned binary download | build from source inside the closure (Go podman; crun and conmon are C, netavark Rust) or replace the build's container need with a bashy-native sandbox | L2 → L3 |
| Go toolchain | pinned go.dev tarball | rebuild Go from its source with the previous Go (Go's own bootstrap chain) | L2 → L3 |
| Go modules (1,764) | pinned in the artifact store as module zips | already source; make the store the only module source (no proxy fallback) and rebuild-verify | L2 → L3 |
| Python (release glue: dist.py, local-release-evidence.py) | pinned static binary | remove: port the glue to Go (languages rule) | L2 → none |
| Zig (C compiler for the Linux launcher) | pinned binary | remove the need: the productgo runtime overlay already carries inherited signal ignores, so check whether the C launcher can go; otherwise build Zig from source | L2 → none or L3 |
| cosign and the signed runners | pinned downloads | cosign builds from Go source in the closure | L2 → L3 |
| nfpm, govulncheck | Go modules, pinned versions | in the closure as modules (L2), then L3 with the rest | L2 |
| Vulnerability database | fetched at scan time | a dated snapshot in the closure; refreshed by a deliberate preload | L2 |
| pnpm and Node to build zcode's CLI from pinned source (yoke c8a9608e) | package manager with a frozen lockfile | vendor its dependencies as source, or a Z.ai CLI binary | L2 → L3 |
| node and pnpm (meet SPA rebuild) | toolchain download and package manager | vendor the SPA's JavaScript dependencies as source; build with a pinned bundler; no package manager | L2 → L3 |

### Creating and shaping apps

| Input | Today | Way out | Level |
|---|---|---|---|
| Language toolchains a starter or shaped app uses (Go, Bash#, node, Python, ...) | provisioned on demand from the internet | each starter declares its toolchain closure; bashy preloads it with the app | L2 |
| App dependencies (Go modules, npm packages) | fetched at build time | captured into the closure when the app is created or adopted | L2 → L3 |
| Models (local inference and embeddings) | pulled from a registry | pinned and held in the artifact store (the offline profile already names them) | L2 |
| Vendor assistants and hosted LLMs | external services | out of scope for independence of the build; the local route (genie on local models) is the independent path | note |

## Stories

1. **Inventory gate.** The contained self-build gate writes the external
   input inventory with levels; each release reports the counts.
2. **L2 closure for dist.** nfpm, govulncheck, a vulnerability database
   snapshot, cosign and the signed runners in the bootstrap closure; dist
   and the receipt run sealed (with Sprint 227).
3. **Python out of the release path.** Port dist.py,
   local-release-evidence.py and the remaining Python snippets to Go.
4. **The C launcher.** Decide from evidence whether the productgo overlay
   makes the native launcher redundant; remove it, or build its compiler
   from source.
5. **Go from source.** The closure carries Go's source; the image's Go is
   built by the previous Go, and the fixed point covers it.
6. **Engine from source, or no engine.** podman's parts built inside the
   closure, or a bashy-native sandbox for the build.
7. **Apps: toolchain and dependency closure per starter.** A created or
   adopted app carries its toolchain and dependencies in the closure; a
   shaped today builds sealed.
8. **Models in the closure.** The offline profile's models pinned and held
   in the artifact store; genie runs on them sealed.
10. **Vendor agent tools without a package manager** (zcode first).
9. **The meet SPA without a package manager.** Vendored sources and a
   pinned bundler.

## Order

Stories 1 and 2 ride Sprint 227. Then 3 and 4 (removals are the cheapest
wins), then 7 and 8 (the app side), then 5, 9 and 6 (the long road).
