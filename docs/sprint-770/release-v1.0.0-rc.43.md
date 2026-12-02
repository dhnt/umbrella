# Release evidence: bashy v1.0.0-rc.43 (Sprint 770 R, story 602bac70)

Followed the published `bashy-release` skill-script (cloudbox `skills/bashy-release`, 48cdbcb). Owner request
2026-12-02: release rc.43 with full gates; the licensed POSIX gate pre-approved on the final candidate.

## Candidate on current heads (step 1)

- bashy main at the freeze: rc.42 fixes (red 3 `43a73a0b`/`25ca2464`, red 2 `b6e723e7`/`77ee7649`), the
  upgrade QA step `19294454`, the rc.43 integration merges, K9a `fe340ce7`/`304dc0a8`, V3 `0a967229`, V10
  `3dd91a78`, C3 `46baaa72`, share-apps docs `def78495`.
- **Outpost pin.** bashy pinned outpost `b62f4a6`, a commit only on the K9 branch `s770-k9-outpost-check`
  (K9a's version-aware binary). Conductor go: merged it into outpost main as `0ce4974` (K9 trailers) after its
  tests on the gate host Linux lane (`cmd/outpost`: main `64ce99d` 646 pass + 1 known failure; merge 648 pass
  incl. `TestFormatOutpostVersion` and `TestOutpostVersionFlagMatchesSubcommand`, the same single known failure
  `TestSSHProxyDirectFirstNeitherFailsFastNoPrompt`, todo d51cdf24); branch deleted. bashy `81f6273a`:
  `bashy mod sync --only outpost` to `0ce4974` (a standalone `GOWORK=off go mod tidy` gives identical
  go.mod/go.sum). Every other sibling pin was at its origin head.
- Umbrella gitlinks: `d2449eb31` (bashy `81f6273a`, outpost `0ce4974`), then `e787d0f88` (bashy C1).

## Gate reuse (gate-loop rule 2)

Compared the gated rc.42 code `84271b3e` with `81f6273a` on the gate host (`go list -deps`, `GOWORK=off`):

| Gate SUT | Module set | In-repo package sources | Decision |
|---|---|---|---|
| sealed Bash gate: `github.com/qiangli/bash/cmd/bash` | identical (8 modules) | gate scripts, tools, fixtures unchanged | **reuse** rc.42's 86/86 both modes |
| licensed POSIX gate: cert-tagged `./cmd/bashy` (the harness's single-binary SUT) | yoke `4f89e450` -> `69b7ac6f` | `internal/agentos`, `internal/mcpcard`, `internal/membernotify` changed | **rerun** (owner pre-approval) |

## Gate reds on 81f6273a (root cause first; conductor go before the fixes)

| Red | Root cause | Class | Fix |
|---|---|---|---|
| `dag test`: `test-release-qa-lane` | The rc.43 integration merge `25ca2464` made the lane's upgrade step require the installed release commit (40 hex, from `--version`) to equal the source checkout's `pristine` ref (the red 3 check) but kept the hermetic test's stub printing `(abc)` with no source checkout. | test defect | bashy `d09b1ae0`: the stub prints a 40-hex commit per release and moves `pristine`; new case: a source checkout left at the previous release fails the lane |
| examples/defaults: `TestOutpostCheckShadowingCopy` | Run through `bashy outpost check`, the embedded script sees an empty `$BASH`, so `pair=''` and the guard tested `/bashy`, which exists in the bashy images (the official build image, `bashy self image`); the check took it as the installed copy and missed the shadowing outpost. Bisected: red in the official image at 81f6273a, 46baaa72 and the K9a merge fe340ce7; green natively (hard link or copy). Traced with `SHELLOPTS=xtrace`: `self=''` in both venues. | product (K9a) | bashy `acdd8727`: an empty `$BASH` falls back to the PATH search (source and embedded copy); the empty `$BASH` under verb-run embedded examples is todo `dedab367` |

**Candidate C1 = bashy `acdd8727c3201102ddc0285a25a18a217d536ac8`.**

## Gate reds on C1 acdd8727 (conductor go before the fixes)

| Red | Root cause | Class | Fix |
|---|---|---|---|
| `dag test`: `TestSiblingPinsAgree` | ycode `3761b97e` (pinned by bashy) required yoke `4f89e450`, older than bashy's yoke `69b7ac6f`: the rc.43 integration bumped yoke (`c6bf8586`/`3c74771d`) without a ycode that requires it (present on 81f6273a too, hidden because `dag test` stopped earlier). | release hygiene (cross-repo pin skew) | ycode `a8f6095` syncs its yoke modules to `69b7ac6f` (its `go test -short ./...` 83/83 on the gate host Linux lane, same as ycode main); bashy `be39bb1c` bumps the ycode/genie pins by hand (bashy<->ycode is a pin cycle) |
| `dag test`: `TestEmbeddedAdaptersMatchSourceTree` | The C3 merge `46baaa72` added `examples/comms/ntfy/ntfy.bsh` without `go generate ./internal/agentos/adapterembed`. | release hygiene (product: the binary lacked the ntfy adapter) | bashy `7cd1605a` (go generate adds exactly that file) |
| `dag test`: `TestAgenticExampleCancellation` | The 250 ms deadline includes interpreter setup; under the full run's load the deadline expired before the provider call (`calls=0`). 20/20 green in isolation, same lane and image; green in the C2 full run. | test (timing under load) | todo `66d9336a` (bashy `ce96ba29`) |
| licensed POSIX gate on C1: arm stopped at payload provenance after 85 s (`approved pair manifest does not match this host manifest`), no TP run | Prepare ran as `do-bootstrap-and-run.sh --role bashy --prepare`, which emits only the bashy host manifest; the single-host Profile B release gate needs `--role both --prepare` (records the GNU and bashy manifests and the pair manifest). | procedure (my invocation) | prepared again with `--role both` on the same host for C2 |

**Candidate C2 = bashy `be39bb1cb35e39981829700d5404dd5b17ebd889`** (umbrella `552d8a5a`).

## Gates on C2 be39bb1c

| Leg | Result |
|---|---|
| Build | PASS (47 s) |
| 2 `dag test` (full) | PASS (803 s) |
| 3 sealed Bash 5.3 gate | reused (rule 2, see above) |
| 4 dispatch e2e, fresh install, cold adapter cache | Linux PASS (111 s), macOS QA host PASS (91 s), Windows native PASS (696 s); cross-built `bashy.exe` `6bf91efc…`, darwin `bashy` `e87334d3…` |
| 5 shaping smoke + regression | PASS |
| examples/defaults module test | PASS |
| free path, empty HOME, no keys | `FREE-OK` on Linux, macOS, Windows (opencode 1.18.35) |
| licensed POSIX shell gate | **PASS**: arm `shell-release-20261202-rc43c2-r1`, `tps=493 pass_group=493 blockers=0 caps=0 runner_failures=0`; retrieval `missing=0 failures=0 manual=0 non_execution_220=10`; the 70 PASS-group non-PASS entries identical by TP name and code to rc.42/s561; `tp-summary.tsv` byte-identical to rc.42 (`b447e40d…`); ledger `4d846f48…` |

POSIX host: ephemeral team droplet (s-2vcpu-4gb lon1, 6 h lease seat), within the approved USD 75 ceiling; approval
cloudbox `a982fca8` (owner pre-approval relayed 2026-12-02); retired by `do-retire-ephemeral.sh` after archived
evidence verification. Only the unrelated long-lived droplet remains in the team.

## Tagged commit

bashy main received `1cad03a7` (s767 V13 follow-up) and `d3e06475` (notify quick replies) after the freeze at
`be39bb1c`; they are **not in rc.43** (conductor confirmed). The notes commit is therefore tagged on a release
branch: **C = `a9afc8a16f0b1675af2174e3181b37cfae155190`** (`release/v1.0.0-rc.43`), single parent `be39bb1c`,
`git diff --stat be39bb1c a9afc8a1` = `CHANGELOG.md`, `docs/releases/v1.0.0-rc.43.md` only. (The same notes also
landed on main as `62b9bc72` on top of the two later commits.)

## Dist (gate host Linux lane, official image `localhost/bashy-build:v1.0.0-rc.40-go1.27.4-1171628e07d3`)

- Warm-up (non-evidence) on C2's code: rc 0, 651 s. Sources at C's pins and clean.
- Measured run 1 on C (07:29 PST): **TimeoutError** `dist budget exhausted before package-amd64-deb` (587 s wall, 24
  of 34 assets). Root cause, venue: CPU contention. Every build stage was 2-3x the rc.42 measured run (stage
  sum 522 s vs 220 s, e.g. `linux/amd64-bashy` 12 s -> 49 s) while four other agents' heavy jobs ran on the same
  host (lanes 1, 2, 3 and the shared WSL podman; load 7-10). My lane1 lease had lapsed during the long gate run
  and another agent held lane1 meanwhile. Conductor directive #20 (Sprint 767) paused gate-host jobs; I waited
  out the holders (Monitor until-loop) to a quiet host (15:59Z, load1 1.42) and held lane1 with a 5-minute
  refresh heartbeat.
- Window run 1 (08:00 PST): warm-up and measured both **ENOSPC** (`No space left on device` under
  `/var/cache/bashy-build/tmp`). Root cause, venue + product hygiene: the lane disk was 100% full (1007 GB, 0
  available); `scripts/dist.py` leaves its `tmp/dist-*` working directory in the shared `bashy-build-cache`
  volume on every run (26 directories since 2026-11-20, 43 GB with other tmp entries). Conductor go: removed only
  the 26 `tmp/dist-*` (lsof 0, no container running) and pruned dangling images only (3; the official image
  untouched): df 100% / 0 -> 98% / 28 GB available. Fix filed as bashy todo `fd1384e7` (p1; after rc.43).

## rc.43-dev published, QA red: defaults (C3)

- Dist window (quiet host, lane1 held with a 5-minute heartbeat): warm-up on C rc 0 (177 s); measured `scripts/dist.sh`
  on C rc 0 in 206 s under the 300 s budget, stage sum 220 s (rc.42: 220 s), 34 assets; load before 2.07 / mid 2.69 /
  after 2.83. Receipt PASS (0 reachable, no override); notes commit N `0a076053`; offline preflight PASS.
- Skill red: the published `bashy-release draft` failed at `draft: view` (`bashy: --json unsupported for gh`: inside
  bashy, `gh` by name is bashy's managed gh verb, whose common-options layer rejects `--json`). Fixed in the skill
  (cloudbox `970a63b`: the GitHub CLI through `$GH`), published + verified (private, identical); the published copy
  then printed 11/11 PASS. Product todo `b54af0cd` (p1).
- One dispatch: run 46927639988, all jobs green; `v1.0.0-rc.43-dev` published 16:47Z, 34 assets identical to the
  receipt-bound bytes (`checksums.txt` `36589bf0…`).
- QA venue: the Windows QA host (it also carries the Linux WSL QA lane) was offline: its host name stopped resolving over
  mDNS, ports 2222 and 22 unreachable; no other route was tried (it belongs to another account). Conductor go: the gate
  host substituted for Windows (native, `install.ps1` into a scratch profile; its own outpost, services and podman
  machine untouched) and for Linux (the documented one-liner in a clean Ubuntu 24.04 container).
- QA on rc.43-dev: install, version = C, free agent PASS on all three OS; upgrade rc.41 -> rc.43-dev and rc.42-dev ->
  rc.43-dev PASS on macOS and Linux (container), source checkout at the installed release (red 3 fixed); macOS tiers
  1-3 + fold PASS (a first tier3 run failed `denial` because I passed the outpost root instead of
  `http://127.0.0.1:27778/app/sandbox`; rerun with the documented URL: 403 "privileged containers are not permitted").
- **QA red: defaults.** Linux container: `bashy-defaults.bsh: line 258: bashy: command not found`, `cannot register
  outpost-profile`; Windows: `defaults: not applied`, replicate-media missing. Root cause (product, pre-existing):
  `self install` ran the defaults step without `BASHY_DEFAULTS_BASHY_BIN`, so `bashy-defaults.bsh` registered through
  the first `bashy` on PATH: none on a fresh machine, or an older copy. macOS "applied" only because the QA host's own
  rc.40 bashy was first on PATH (masked); rc.42's Linux "applied in full" was masked the same way (an older bashy in
  that WSL host's /usr/local/bin). Conductor: fix as C3 from the release line, no promotion with a known limitation.
- C3 = bashy `c93432481e3cd2929d413a9381f07a1b3b16a7e0` (`release/v1.0.0-rc.44`, parent C `a9afc8a1`): self install
  sets `BASHY_DEFAULTS_BASHY_BIN` to the installed binary (a caller's value wins); `bashy-defaults.bsh` prefers the
  running bashy (`$BASH`) over PATH. Regression `TestApplyUsesRunningBashyNotPath` (no bashy on PATH; a failing older
  bashy on PATH) and `TestSelfDefaultsEnv`: RED at C (`bashy: command not found`; `path bashy used`), GREEN at C3, in
  the official image on the gate host. Released as `v1.0.0-rc.44` (the skill's rule: the next -dev whose bare tag is
  free; the published rc.43-dev tag is never moved).
- Disk: before the C3 legs the lane was at 10 GB free (99%) after other agents resumed; I removed only my own finished
  release scratch (rc.42/rc.43 legs and dists, check directories): 4.5 GB -> 33 GB free.
- C3 gate legs on `c9343248` (load ~12, two other agents' jobs): build, Linux dispatch e2e (121 s), shaping smoke,
  cross-builds, free path PASS; `dag test` 29 packages ok + 2 load-timing failures (`TestAgenticExampleCancellation`,
  todo 66d9336a; `TestFixtureTerminalControl`), both green in isolation at C3 (10/10, 5/5); **examples/defaults red**:
  `TestApplyFetchesRegistersAndReports` (registration missing `exec.0=bashy`). Root cause (my fix): `runtime_bin` is
  also the interpreter each registered command records, and c9343248 made it the running bashy's absolute path.
  Fixed in `23989d63` (only `bashy_bin`, the binary that makes the setup calls, prefers `$BASH`; `runtime_bin`
  unchanged from C). On C3' `23989d63`: examples/defaults full PASS, agentos self tests PASS, regression RED at C.
- Licensed POSIX for C3 first refused before provisioning: `bashy approved revision is not present in its origin
  default branch` (the harness requires the approved bashy commit to be an ancestor of bashy's origin/HEAD,
  `validate-transfer-approval.sh:256`). Conductor go: `release/v1.0.0-rc.44` merged into bashy main with --no-ff
  (`02e5a398`, merge-tree clean), which also lands the fix on main; umbrella `6d400cb1` pins C3'; approval cloudbox
  `27760e1c`.
- rc.42 record corrected on umbrella main (`58265b156`): its Linux "defaults applied in full" was masked.
- C3' gate legs on `23989d63`: build, `dag test` (717 s), Linux dispatch e2e (77 s), shaping smoke, examples/defaults,
  cross-builds, free path PASS; macOS dispatch e2e (92 s) and Windows dispatch e2e on the gate host (408 s) PASS.
  Licensed POSIX shell gate on C3' (arm `shell-release-20261202-rc44-r1`, approval `27760e1c`, umbrella `6d400cb1`):
  PASS, `tp-summary.tsv` identical to the baseline (`b447e40d…`), ledger `678542cc…`; the ephemeral host was retired.

## rc.44-dev published, QA red: Windows defaults (C4)

- Notes commit T `0480c50c` (docs only, single parent C3'). Dist window (conductor directive #37): warm-up on T rc 0
  (215 s); measured `scripts/dist.sh` on T rc 0 in 148 s under the 300 s budget, stage sum 128 s, 34 assets; load
  before 0.11 / mid 2.93 / after 2.85; df 111 GB free before, 101 GB after. Receipt PASS (0 reachable), offline
  preflight PASS, notes commit N `8bb61ea2`; the published skill's `draft` 11/11 PASS; one dispatch (run
  46956593611), all jobs green; `v1.0.0-rc.44-dev` published 19:59Z, 34 assets identical to the receipt-bound bytes
  (`checksums.txt` `ad0f1b88…`).
- QA on rc.44-dev: Linux (clean container, clean PATH and rc.42 first on PATH) and macOS (clean PATH and the host's
  rc.40 first on PATH) defaults applied, replicate-media tool, version, free agent PASS; Linux upgrade rc.41 and
  rc.42-dev -> rc.44-dev PASS; macOS tiers 1-3 + fold PASS. **Windows (gate host substituting): defaults not
  applied in both PATH modes** (`defaults: not applied (exit status 1)`, replicate-media missing); install,
  version, free agent PASS.
- Root cause (product defect in the shell engine on Windows, latent; exposed by data size): `bashy-defaults.bsh`
  piped `DEFAULT_COMMANDS` into `while read` loops whose body starts `bashy commands show/add`. On Windows such a
  loop hangs once the piped text passes the 4 KiB pipe buffer (repro on the gate host at the published bytes:
  2,939 B completes, 5,879 B and 11,759 B hang with no child process; plain `--norc` hangs too; an older bashy
  engine hangs too; a spawn-free body completes). The installer's 3-minute defaults timeout (`self.go`) turned the
  hang into `exit status 1`. The list was 3,946 B at rc.42-dev and crossed 4,096 B at bashy `68fa8c05` (rc.43
  integration); rc.43-dev's Windows failure had the same cause behind the PATH masking. Engine todo `6aaafb37`
  (umbrella `e0a1c5d68`).
- C4 = `22600fe6` (here-string loops in both copies; `TestApplyLargeListDoesNotHang` with the list padded past
  8 KiB, `TestNoPipeFedLoops`). Control on Windows against T's pipe form: the large-list test times out at 4 min and
  the guard names both loops; on C4 both PASS.
- Windows red on C4 (first native Windows run of `TestApplyUsesRunningBashyNotPath`): `exec.0 (the executable) is
  empty`. Root cause (product, Windows only): `runtime_bin`, the exec.0 each registered command records, was a PATH
  lookup on Windows; outpost `install.ps1` runs `bashy self install` before its directory is on PATH, so a clean
  install recorded nothing and a host with an older bashy recorded the older copy (C3 had fixed only the setup
  calls). Fixed in `ac7bd238`: on Windows exec.0 resolves `BASHY_DEFAULTS_BASHY_BIN`, then the running bashy, then
  PATH; Unix keeps the bare `bashy`; the test asserts the recorded exec.0 (Windows: the installed bashy, never empty,
  never a bashy copy first on PATH).
- Landed on bashy main by `--no-ff` merge `bc262286` (examples/defaults green on the merge first; main's list is
  4,453 B).

## Gates on C4 `ac7bd238` (released as v1.0.0-rc.45)

- Gate host Linux lane (official image): build; `dag test` PASS (949 s, load 1.6 -> 7.5 with Sprint 767's rerun on
  lanes 2/3); Linux dispatch e2e PASS (110 s); examples/defaults PASS (Linux) and PASS natively on Windows (both
  PATH shapes, recorded exec.0); cross-builds; free path PASS on all three OS; macOS dispatch e2e PASS (98 s);
  Windows dispatch e2e PASS (703 s). Shaping smoke and the sealed Bash 5.3 gate carried (change confined to the
  defaults script; the bash gate's module set and sources unchanged).
- Licensed POSIX: umbrella `f334ee33` pins C4; owner pre-approval recorded as cloudbox `e11fd95`. The first launch
  was refused at validation before anything was provisioned ("public umbrella HEAD differs from approved
  revision"): my local gate record still named the rc.44 approval; corrected, relaunched. Arm
  `shell-release-20261202-rc45-r1`: PASS, `tp-summary.tsv` identical to the baseline (`b447e40d…`), ledger
  `e7481cd5…`; the ephemeral host was retired by its documented retire (only a foreign droplet remains).

## v1.0.0-rc.45 released and promoted

- Notes commit T45 `d638da3e` (docs only, single parent C4b). Quiet window (Sprint 773 directive #2, after Sprint
  767's rerun finished): warm-up on T45 rc 0 (243 s); measured `scripts/dist.sh` on T45 rc 0 in 152 s under the
  300 s budget, stage sum 135 s, 34 assets; load before 0.60 / mid 2.37 / after 2.98; df 87 GB free before, 78 GB
  after. Receipt PASS (0 reachable, no override), offline preflight PASS, notes commit N `d66e96ff`; the published
  skill's `draft` 11/11 PASS; one dispatch (run 46986234148), all jobs green; `v1.0.0-rc.45-dev` published 22:40Z,
  34 assets identical to the receipt-bound bytes (`checksums.txt` `d98d38dd…`).
- QA on rc.45-dev (published bytes):
  - Linux (clean Ubuntu 24.04 containers, non-root, empty HOME): clean PATH and rc.42 first on PATH: defaults
    applied, replicate-media tool, version, free agent PASS. Upgrade lanes rc.41, rc.42-dev, rc.43-dev and
    rc.44-dev -> rc.45-dev PASS (source checkout follows the release, moved adapter runs before and after).
  - macOS: clean PATH and the host's rc.40 first on PATH: defaults applied, replicate-media, version, free agent
    PASS; tier1, tier2, tier3 (incl. denial) and the native fold PASS against an rc.45 scratch outpost.
  - Windows (gate host substituting for the offline QA host; scratch profiles, its own outpost untouched): clean
    PATH and the host's bashy first on PATH: defaults applied, recorded exec.0 = the newly installed `bashy.exe`
    (not the PATH copy), replicate-media, version, free agent PASS; the user Path restored.
- Tier verdict `release/tier-verdicts/d638da3e.json` at promotion (bashy `257713e9`): PASS with the darwin native
  fold; the Linux and Windows native folds were recorded as not run. Amended after promotion (below).
- Promotion: `refs/qa/v1.0.0-rc.45/{linux,darwin,windows}` at T45; bare tag `v1.0.0-rc.45`; `promote.yml` run
  46989710826 green; the stable release has 28 assets (the six `-dev`-versioned Linux packages are not promoted,
  by design) and `checksums.txt` identical to the `-dev` (`d98d38dd…`); registration `{"ok":true,
  "prerelease":false}`.
- Pins moved forward only: the conductor had already moved the umbrella to current heads (bashy containing the C4
  merge); I bumped bashy once more to `257713e9` (the verdict commit), umbrella `9456600f5`. Todo 49055f66 closed
  through Sprint 771 (submit + accept; umbrella `fdb0bde64`).
- Hosted coordination sync returned `401 Unauthorized` on board posts during this release (local board unaffected);
  noted, not chased (conductor).

## Native tiers on Linux and Windows (after promotion; conductor ruling before accepting R)

- Venue (the release QA host still offline; gate host, lane1 claimed): the promoted `v1.0.0-rc.45` installed with the
  documented installers into scratch homes (Linux: the WSL lane, the lane's rootful podman; Windows: native scratch
  profile, user Path restored, engine = the dedicated gate podman machine via `CONTAINER_HOST`, so bashy runs no
  podman machine start/init/stop and the host's default machine, which serves a live service, is never touched).
  Scratch outposts served `/app/sandbox` on loopback scratch ports for the denial probe; one-time adapter builds were
  warmed outside the tier budgets.
- Linux: tier1, tier2, tier3 (engine, run, units, denial, residue) and the native fold PASS.
- Windows: tier1 and tier2 PASS. **Red before tier3's probes**: the image from `bashy self image --version
  v1.0.0-rc.45` run on the Windows client failed `crun: the path /bashy exists but it is not executable`. Root cause
  (product defect, pre-existing since `3921544a`, 2026-09-20; not an rc.45 regression): the scratch Containerfile's
  `COPY bashy /bashy` takes the mode from the build-context tar, which the Windows podman client writes without
  Unix exec bits (exported image: `-rw-rw-rw- bashy` from Windows, `-rwxr-xr-x bashy` from WSL Linux, same
  binary); rc.41's Windows tier3 image had been built another way. Todo `be898a18` (umbrella `2b7a69bd3`): fix in
  the next release with `COPY --chmod=0755` and a Windows-built image test.
- Conductor go (a): the WSL-built image of the same promoted release (`/bashy -rwxr-xr-x`, runs `--version` =
  `d638da3e`) loaded into the gate machine after removing the non-runnable one; Windows tier3 (engine, run, units,
  denial, residue) and the native fold PASS.
- Tier record amended on bashy main (`140b9865`): `folds_required` = linux, darwin, windows, all three folds PASS,
  with the venue and image substitutions and `be898a18` recorded. Scratch homes, the scratch profile, the images
  I created and the scratch outposts were removed afterwards; lane1 released.
