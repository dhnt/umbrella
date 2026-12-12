# Sprint 227 (rescoped): bashy builds itself, contained

Owner, 2026-12-12:

- "make bashy 100% contained to build itself consistently without depending
  on any external tools (external required tools could be registered and
  pinned to the version known to be working)"
- "anything depending on the mercy of a system is unreliable and not
  repeatable. the whole problem bashy is designed to replace."
- "use bashy based base image instead" (of a distribution image and apt)
- "bashy should [not] need any apt/pkg managers, its registered cmd is the
  pkg management"
- "bashy must not depend on any third party pkg manager"; "pnpm if needed,
  register it"
- "I could [not] stress enough, never use/depend on third party pkg
  manager; it breaks and contradict the feature of bashy" (this supersedes
  "pnpm if needed, register it")
- "bash command registration is the machinery for extending beyond
  cloudbox/dhnt/bashy to custom apps"

Scope (owner, 2026-12-12): "only need a self contained air gapped
environment for building bashy/dhnt stack itself, no need for general tool
for all apps for this sprint". Order: "prioritize, kiss/mvp".

## North star: "The Independence Day"

Owner, 2026-12-12: "the ultimate ideal state for dhnt/bashy is when a self
contained and closed system where new apps are created/shaped without any
additional external tool (or even source) 100% independence from other
systems/packages/modules (whatever)". This sprint is the first step (no
host and no live network); the next steps are a pinned closure held as
source that bashy rebuilds itself. The contained gate's inventory of
non-bashy inputs is the measure: it only goes down.

## Priorities

- **P0 (ships rc.52):** the pinned engine by default (done); the host side
  of the self-build runs on bashy alone, with PATH holding only bashy (done:
  run.sh through bashy, rpm lists in Go); the bashy-based FROM-scratch build
  image with no package manager inside (pinned Go and Python binaries,
  bashy's git, `tools/pkglist` for deb and rpm, no pnpm in the release
  path); Sprint 838's image roll, dist and receipt through `bashy oci`; the
  gate records every pin and digest.
- **Air-gapped is P0 (owner, 2026-12-12: "why need outbound networking?
  the whole point is self contained/airgapped").** One preload step on the
  host (`bashy self bootstrap` into the artifact store, plus the pinned Go
  and Python tarballs and the dist tools) is the only network use; the
  image roll, the fixed point, dist and the receipt all run with
  `--network=none` (`BASHY_BUILD_OFFLINE=1`, the store mounted, modules
  from bashy's loopback proxy). First bootstrap: Go 1.27.5 and 1,764
  modules in about a minute. Still to add to the closure: nfpm,
  govulncheck with a vulnerability database snapshot, cosign and the
  signed runners.
- **Later:** the rest of this plan (other platforms, Python to Go, cgo
  lanes, deferred 227 stories).

Probe, 2026-12-12, gate host, PATH holding only a bashy built from
92abf874, with the distribution's Podman 4.9.3 installed: `bashy podman`
ran the pinned Podman 6.1.2 (netavark, its own crun, bashy's nft helper),
used the same image store (it sees the locked rc.40 builder) and ran a
bridge-network container.

## Status (2026-12-12)

Done and pushed: the pinned engine by default on Linux (bashy 92abf874);
run.sh through bashy (8a6ec353); rpm and deb file lists in Go
(`tools/pkglist`, 5b4cad4b and 79649476); the FROM-scratch bashy-based
build image with pinned Go and static Python, dist on bashy's git, and the
image-side scripts on bashy fetch, jq, sha256sum, gzip and git (79649476);
yoke 3cbc477a: `fetch -o` byte-exact, native `submodule update`, and
`rev-parse REV:PATH` resolving the path (it used to answer REV's commit).
Running: the contained roll on the gate host.

## Why the sprint is reopened

Sprint 227 (2026-09-21, air-gapped bashy image) closed in under two hours,
with four stories deferred. Its gate (`airgap-image.yml`) removed podman and
docker from PATH because "a host podman on PATH would win". On a host that
has a system podman, bashy ran that podman instead of its own. The gate then
failed on every release tag from rc.23 to rc.28 and stopped running.

Sprint 838 hit the gap: rolling the official build image went through the
gate host's distribution Podman 4.9.3, and the run failed on a missing
`iptables` in the host PATH. The build image itself is Ubuntu plus apt
packages.

## Goal

From the bashy release download and a source checkout, bashy rebuilds
itself and its release with nothing taken from the host but a Linux
kernel. That covers the official image roll, `dag dist`, the security
receipt and the fixed point.

- **The stack pins its own tools in its own source.** For building
  bashy/dhnt itself, every tool that is not bashy is pinned in bashy's code
  and locks (binmgr pins with version and per-platform digest, like the
  podman pin; image.lock), or replaced by Go (like `tools/pkglist` for rpm
  file lists). bashy fetches and verifies on first use. Command
  registration (`bashy commands add`) is the same idea for custom apps
  beyond cloudbox/dhnt/bashy, and is not used by the self-build.
- **No system package manager, nothing unpinned.** No apt, dpkg, yum,
  apk or brew installs anything, and no tool is taken from a host or a
  distribution. No third-party package manager is used at all, pinned or
  not: no pnpm, npm, pip or uv either. A tool the build needs is a pinned
  binary bashy fetches and verifies, or Go. Go modules are pinned by
  go.sum and served from bashy's module cache and proxy.
- **The official build image is bashy-based.** It is FROM scratch with the
  static bashy, and bashy fetches its pinned toolchain into it.
  No distribution image.
- **Nothing on the host.** A run never depends on what a host or a
  distribution happens to have.

## Inventory and target

| Where | Tool | Today | Target |
|---|---|---|---|
| host | podman, crun, conmon, netavark | host podman wins on PATH | the pinned podman-static v6.1.2 (bashy's own pin, checksummed); a host podman only with `BASHY_PODMAN_SYSTEM=1` |
| host | iptables / nft | host binaries | bashy's pure-Go nft helper (Sprint 530) |
| host | `/bin/sh` for build.sh, run.sh, dist.sh | host shell | bashy |
| host | sed, cut, mktemp, cp, sha256sum, tar | host coreutils | bashy's coreutils |
| host | git (clone the sources) | host git | bashy (`bashy src fetch`, bashy's git) |
| host | python3 (`dist.py --plan`) | host python | inside the image (pinned) |
| host | apt-get download, dpkg-deb, python3 (stage rpm) | host apt | removed: rpm file lists are read by `tools/pkglist` (Go, done) |
| image | base OS | Ubuntu by digest, apt snapshot | none: FROM scratch with the static bashy |
| image | CA roots, time zones, locale | apt packages | built into bashy (x509roots fallback, Go tzdata) |
| image | shell, coreutils, curl, xz, make | apt | bashy itself; make stays a refusing stub |
| image | Go | tarball fetched by curl in the Containerfile | the same pin, fetched by bashy (`bashy go`) |
| image | C compiler (the release's Linux launcher) | apt build-essential | zig (`zig cc`), pinned by bashy |
| image | git | apt | bashy's git; a pinned git only for a missing verb |
| image | python3 (dist.py, release evidence) | apt | a pinned standalone Python (MVP); Go after the MVP |
| image | rpm (package check) | host apt-get download | `tools/pkglist` (Go, done) |
| image | cgo libraries (gpgme, btrfs, devmapper, seccomp) | apt | not used by the release (CGO_ENABLED=0); the cgo test lanes get pinned libraries after the MVP |
| image | cosign, govulncheck, nfpm | pinned versions | pinned in bashy (unchanged) |
| image | node, pnpm (the meet SPA freshness check) | pnpm install, then a rebuild | out of the release path: the release embeds the tracked SPA bundle. Rebuilding the SPA without a package manager is a later story |

The self-build's pins live in bashy's source (binmgr pin tables and
tools/bashy-build/image.lock), so a source checkout carries its own
toolchain list.

## MVP (ships with rc.52; Sprint 838 is the test)

1. **Pinned engine by default on Linux.** `bashy oci`/`bashy podman` runs
   bashy's pinned engine and never a host podman, unless the caller sets
   `BASHY_PODMAN_SYSTEM=1`. Errors name the fix. Story 2552f8d5f1f8; the
   code is done and unit-tested.
2. **Pinned toolchain.** Go, zig, standalone Python, cosign, govulncheck,
   nfpm are pinned in bashy's source by version and digest;
   the rpm reader is Go (`tools/pkglist`, done). Where a tool has no pinned release
   download, the gate says so by name. No package manager is called.
3. **The host side runs on bashy alone.** build.sh, run.sh and the dist
   driver run under bashy, with PATH holding only bashy. No absolute host
   tool path (`/usr/bin/dash`, `/usr/bin/python3`) remains.
4. **The bashy-based build image.**
   - `Containerfile.base` and `Containerfile` become FROM scratch: the
     static bashy, then bashy fetches its pinned toolchain into the image's
     cache.
   - run.sh's dash fork, which clears the signal mask podman-init leaves,
     is done by bashy itself.
   - image.lock records every pin.
   - The cgo test lanes keep the current image until their libraries are
     pinned (after the MVP).
5. **The contained self-build gate.**
   - **Venue.** The gate host, which has a system podman installed; PATH
     holds only bashy.
   - **Roll.** The previous release builds the candidate's bashy-based
     image, the candidate rebuilds itself, and the fixed point must be
     byte-identical.
   - **Then** `dag dist` and the receipt.
   - **Inventory.** The gate writes each tool bashy fetched or ran, with
     version and digest.
   - **Fails on** any exec outside bashy, its cache or the image: a system
     package manager or any tool bashy does not pin.
   - This builds Sprint 838's rc.52.
6. **The airgap image gate runs again**, on the gate host, without the
   PATH scrub, and its doc rows match (`sf` and `slack` drifted).

## After the MVP (filed, not in rc.52)

- macOS and Windows: the pinned engine by default. Their engine runs in a
  machine VM, and today a host podman wins.
- The Python glue in the release path (`dist.py`,
  `local-release-evidence.py`) moves to Go, under the languages rule.
- The cgo test lanes' libraries are pinned by bashy, and the lanes
  move to the bashy-based image.
- The deferred 227 stories: externals pre-seed (227.2), image size (227.4),
  Windows image (227.5) and the macOS bundle (227.6).

## Non-goals

- Rewriting podman, crun or the kernel's packet filter in Go.
- Changing what the release contains (the launcher's compiler changes, not
  its function).
- Hosted (cloudbox) deploys.

## Compatibility

A Linux user who relied on `bashy podman` running their own podman sets
`BASHY_PODMAN_SYSTEM=1`. The gate checks whether the pinned engine and the
host podman share an image store.

## Acceptance

- The MVP gate passes on the gate host with a system podman present and
  PATH holding only bashy.
- No system package manager runs, and every tool used is bashy or a tool
  bashy pins.
- The fixed point is byte-identical.
- The inventory is recorded.
- The airgap gate is green with no scrub.
- rc.52 is built by this path.

## Risks

- **The engine's image store.** The pinned engine's storage may differ from
  the host podman's. Then the locked rc.40 image is loaded into it once
  (save and load through bashy), or the chain restarts from the rc.40 seed.
- **Kernel needs.** The pinned engine needs user namespaces or root on the
  host. That's the kernel, not a tool.
- **No pinned release.** A tool without a static or pinned release download
  (rpm, possibly git verbs) needs a pinned build of its own or a Go
  replacement. The gate names each.
- **The launcher's compiler.** The release's Linux launcher is built with
  zig cc instead of gcc. Its bytes change once, and the signal-snapshot
  test must pass on it.

## Budget and order

- **Budget:** about one to two days.
- **Order:** 1 (done) → 2, 3 and 4 → 5, which rolls the new image and
  builds rc.52 → 6.
- **Roll chain:** the rc.40 image builds the first bashy-based image, so
  the chain is kept. The candidate then rebuilds itself in its own
  bashy-based image, and the fixed point must hold.
- **Venue:** the gate host only; nothing runs on the dev box.
