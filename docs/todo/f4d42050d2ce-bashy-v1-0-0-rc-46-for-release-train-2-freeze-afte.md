---
id: f4d42050d2ce
kind: task
title: 'bashy v1.0.0-rc.46 for release train 2: freeze after Sprint 740, gates once on the frozen commit, one GitHub build, QA tier verdict, hosted gate approval, promote'
seq: 3495
status: done
priority: p0
labels:
    - release-train
created: 2026-12-03T16:29:00.034262Z
assignee: claude-opus5.5
sprint: 779
sprint_id: 0d57f46c-8e6a-5398-85a0-2ca1fdb75012
sprint_title: 'Release train 2: hosted v0.18.88 (Sprints 767, 772, 777, 778, 740) + live checks'
closed: 2026-12-03T21:56:19.795732Z
closed_by: claude-opus5.5
---

Owner 2026-12-03: bashy v1.0.0-rc.46 ships in release train 2 with hosted v0.18.88 (f9b2b45e), carrying every change on bashy/yoke/outpost main since rc.45 (d638da3e, 2026-12-02), including ALL of Sprint 740 (L1 reporting, L2 bashy offer ledger + offer_ledger MCP tool, G4 gate). No v1.0.0 bare release (needs POSIX certification and explicit approval).

Contents by sprint since rc.45 (bashy commits; yoke/outpost alongside): 776 always-on steward; 780 tray Steward window; 777 contact card, contacts sync, sphere chat; 767 vendor UI mesh clients; 773 one shapeable workflow; 772 plugin package for /mcp/shape; 770, 774; 740 usage ledger clients. The release record lists them by story at freeze.

Steps (procedure: kb bashy-release / memory of the rc path; one GitHub build per release):
1. Freeze after Sprint 740 G4 passes: `bashy mod drift` clean for bashy, yoke, outpost, ycode (sibling pins agree; ycode's yoke pin, genie replace, src_mount pins), umbrella gitlinks equal each repo's origin head. Record the freeze SHAs here.
2. Gates on the gate host at the frozen commit, once: `bashy dag test` and `bashy dag test-bash-gate` (sealed, both modes, compare fixture names with rc.45), yoke `go test $(go list ./... | grep -v /external/)`, outpost `go test -short ./...`, Sprint 740 G4 (TAAS_T1=1 TAAS_LEDGER=1) and the 777 contact-card e2e. Carry known red tests by name; any new failure blocks (root cause first).
3. Push `v1.0.0-rc.46-dev` at the frozen commit (release.yml, one GitHub build).
4. Tier verdict on the release QA hosts (darwin, windows, linux), commit release/tier-verdicts/<c8>.json, QA refs.
5. Hosted release gate approves the candidate (the hosted scratch image embeds bashy) before the v0.18.88 image build.
6. Promote: bare tag v1.0.0-rc.46 + promote.yml; checksums identical to the -dev release; scratch image byte-promoted.
7. Live: `bashy update` on a QA host reports rc.46; `bashy offer ledger --help`, `bashy profile show` present.

Owner: release conductor; workers only for failures found by the gates (each with a recorded root cause). Closes when promoted and the live check passes.

## Gate reds on candidate C = bashy 888d106f (2026-12-03, bashy leg; stopped for the conductor's go)

Gate host Linux lane, official image `bashy-build:v1.0.0-rc.40-go1.27.4-1171628e07d3`. Green: build (83 s); sealed GNU Bash 5.3 gate 86/86 in both modes, every fixture name `passed` (334 s, rerun, not carried); Linux dispatch e2e from a fresh install, cold adapter cache (100 s); shaping smoke + regression; examples/defaults module; cross-builds (darwin/windows bashy + e2e test binaries); Linux free path `FREE-OK`. **Red: leg 2 `dag test` (762 s), three causes:**

| Red | Root cause | Class | Proposed fix |
|---|---|---|---|
| `TestSiblingPinsAgree` | ycode b6054411 requires bashsharp 0f03da9f, older than bashy's 3728f383: the freeze pin cascade moved bashsharp in bashy but not in ycode. | release hygiene (conductor's cascade) | ycode: bashsharp 3728f383 (+tidy); bashy: ycode + genie replace to it |
| `TestStage0StatsAdapterEndToEndParity` (`jq -r .x`: stderr `go: downloading github.com/qiangli/yoke …61f550f3`) | bashy's nested `custom/go.mod` and `optional/go.mod` still pin yoke 61f550f3 (skipped by the S780 bump b715fd23, the S740 bumps and the freeze cascade); the on-demand adapter build downloads that yoke on a cold module cache and the download line lands on stderr. Rerun alone on the warmed cache: PASS. | release hygiene (pin skew; venue-sensitive) | custom/ and optional/: yoke modules to the root pin fba0eb8c |
| `TestStewardAppStartTakesTheSeatInProcess`, `…RefusesAWrongEpochAndChangesNothing`, `…AutoStartUnlessStoppedOnPurpose`, `…StartClearsStoppedByUser` | The S780 steward-app tests (4fc804dd, b715fd23) assume a host machine identity and `$USER`. The official build image has an empty `/etc/machine-id` and no `USER`; the product refuses by design ("cannot establish a stable machine identity", then "authorization must name the operator (--actor)"). Same image: RED without, all 6 GREEN with `BASHY_HOST_ID` + `USER` set. First run of these tests in the release venue. | test defect | tests set `BASHY_HOST_ID` and `USER` with `t.Setenv` |

All three fixes change C; the sealed Bash gate SUT is unaffected (module set and sources), the licensed POSIX SUT (cert `./cmd/bashy`) changes with the ycode pin, so the licensed gate reruns on the new candidate.

## Gates on C2 = bashy 22acc351 (umbrella 09e9de74a), all GREEN (2026-12-03, bashy leg)

C2 = 888d106f + 87899eac (custom/ and optional/ yoke pins), f2e5dfa5 (steward-app tests set BASHY_HOST_ID and USER), 22acc351 (ycode b882ae29, bashsharp pin agrees). Gate host Linux lane, official image:
- build; `dag test` PASS (769 s); Linux dispatch e2e PASS (87 s); shaping smoke + regression; examples/defaults; cross-builds; Linux free path FREE-OK.
- macOS QA host: dispatch e2e PASS (94 s), FREE-OK.
- Windows native on the gate host: dispatch e2e PASS (398 s), FREE-OK; examples/defaults module PASS natively.
- Sealed GNU Bash 5.3 gate: carried from 888d106f (86/86 in both modes, every fixture name passed). The bash SUT module set is identical (go list -deps of github.com/qiangli/bash/cmd/bash), and the gate sources are unchanged.
- Licensed POSIX shell gate on C2: PASS. Arm shell-release-20261203-rc46-r2, approval cloudbox 3904ad51; droplet 626064190 reused via --refresh. tps=493, pass_group=493, blockers=0, caps=0, runner_failures=0; retrieval missing=0, failures=0, manual=0, non_execution_220=10. tp-summary.tsv byte-identical to the baseline (b447e40d); ledger 9555be0a.
- Notes commit T 38523acd (docs only) is on bashy main. Not tagged.

HOLD (conductor, 19:09Z): the hosted gateway-mvp is red, and the bisect points to a public module, so the candidate will change; Sprint 781 B1+B2 and B3 join the re-cut. The dist was stopped during its non-evidence warm-up. The droplet is kept for the re-cut (lease to ~00:12Z).

## rc.46-dev published; QA red on the rc.45 upgrade (2026-12-03, bashy leg; stopped for the conductor)

Release line: notes commit T 38523acd (docs only, single parent C2 22acc351) on `release/v1.0.0-rc.46` (bashy main had moved to e6723801). Licensed-gate droplet 626064190 retired after archive verification. Dist on the gate host, quiet: warm-up 365 s, then the measured run 208 s under the 300 s budget, 34 assets, stage sum 209 s; receipt PASS (licenses, 0 unwaived reachable); git note N 89a62b19; verify-local-release-gate PASS. Draft (34 assets, one Signing line); tag `v1.0.0-rc.46-dev` at T; `bashy-release draft` 11/11 PASS; one dispatch, run 47190490704, all jobs green; published 20:14Z; the 34 published digests equal the receipt-bound bytes (checksums.txt 7f66e5d5).

QA on the published bytes (approved substitution: Linux in clean containers, Windows natively on the gate host, macOS on its QA host):
- macOS, clean PATH and the host's rc.40 first on PATH: install, defaults applied, replicate-media, version, free agent PASS.
- Linux, clean PATH and rc.42 first on PATH: the same checks PASS. Upgrades rc.41, rc.42-dev and rc.44-dev -> rc.46-dev PASS.
- **RED: upgrade rc.45 -> rc.46-dev**: `qa-lane: FAIL upgrade: source checkout at d638da3e…, installed release at 38523acd…`.
  - Root cause (release-line defect, pre-existing since rc.45): rc.45 was tagged on its notes commit d638da3e on `release/v1.0.0-rc.45`, and that commit never reached bashy main (only the C4 code merged, through bc262286). rc.46 descends from main, so it is not a descendant of the rc.45 tag. `bashy src` refuses the upgrade ("not a descendant … would clobber history"), and every rc.45 install keeps its rc.45 source checkout after upgrading. The macOS QA host shows the same refusal message.
  - Fresh installs and upgrades from rc.44-dev and older are unaffected.
- Windows QA had not finished when this was recorded.
- macOS tier3: the image build failed with `exec: "krunkit": executable file not found`. Cause (venue, not rc.46): the published rc.45 binary picks the same libkrun provider on this host. rc.45's tier3 found the host's applehv "bashy" machine already running; that machine was stopped at rc.45's cleanup. The libkrun machine this run created was removed. Tiers are not run yet.

Options for the conductor:
(a) Promote rc.46 with a documented limitation: rc.45 users run `bashy src upgrade bashy <commit>` after moving the checkout aside, as the warning says.
(b) Merge `release/v1.0.0-rc.45` into bashy main (docs only), then cut rc.47 from main with the same gated code, so that rc.45 is an ancestor.
(c) A product fix in `bashy src`: a pristine release checkout with no local commits may move to a non-descendant release; this ships in the next rc.
Nothing is promoted; no QA refs or bare tag exist.

## Conductor decision (b): rc.46 not promoted; rc.47 ships the same gated code (2026-12-03, bashy leg)

- bashy main: `release/v1.0.0-rc.45` (d638da3e) merged with --no-ff as b6dc48fa. Tree diff from main: none (the identical rc.45 CHANGELOG section and notes were already there). The commit message records the root cause.
- `release/v1.0.0-rc.47`: from T 38523acd, merged with d638da3e (76ae956b, no tree change), plus the rc.47 notes commit **T47 ce53ee9e**. `git diff --stat 22acc351 ce53ee9e`: CHANGELOG.md +71, docs/releases/v1.0.0-rc.45.md +42, docs/releases/v1.0.0-rc.46.md +58, docs/releases/v1.0.0-rc.47.md +63; 4 files, 234 insertions, docs only. Merged into main with --no-ff as 4227067b.
- **Gates carried to T47** (the code is identical to 22acc351, as the diff above shows): sealed Bash 86/86 in both modes; `dag test`; dispatch e2e on Linux, macOS and Windows; shaping smoke; defaults (Linux + native Windows); licensed POSIX arm r2 PASS, identical to the baseline.
- Dist on T47 (warm cache from the rc.46 dist, so no warm-up): rc 0, 34 assets, stage sum 269 s. Receipt PASS (0 unwaived reachable); note N a9a4c392; verify PASS. Draft: 34 assets, one Signing line. Tag `v1.0.0-rc.47-dev` at T47; `bashy-release draft` 11/11 PASS; one dispatch, run 47200075603.
- Product follow-up todo bashy 2923fab0 (p1, no sprint): `bashy src` should move a pristine release checkout to a non-descendant release.

## rc.47-dev published; QA nearly green; one intermittent red on the Windows free agent (2026-12-03, bashy leg; stopped for the conductor)

- release.yml run 47200075603: all jobs green; published 20:59Z; the 34 published digests equal the receipt-bound bytes (checksums.txt 630c68c0).
- QA on the published bytes:
  - macOS: clean PATH and rc.40 first on PATH: install, defaults, replicate-media, version, free agent PASS.
  - macOS tiers: tier1, tier2, tier3 (engine, run, units, denial, residue) and the native fold PASS. Venue: the host's applehv "bashy" machine was started with CONTAINERS_MACHINE_PROVIDER=applehv for tier3 and stopped again afterwards, as rc.45's cleanup did; the scratch outpost was stopped.
  - Linux (clean containers): clean PATH and rc.42 first on PATH: all PASS. Upgrades rc.41, rc.42-dev, rc.44-dev, **rc.45 and rc.46-dev -> rc.47-dev PASS** (the rc.45 lineage fix works).
  - Windows (gate host, scratch profiles): asis (the host's bashy first on PATH): all PASS incl. free agent. Clean PATH: install, defaults, exec.0 = the installed bashy.exe, replicate-media and version PASS; **free agent FAIL**.
- **Windows free-agent red (intermittent):** 4 runs on the rc.47 bytes gave 2 PASS and 2 FAIL, with a different signature each time. Both fail in the first-use opencode adapter build (Go download and compile into a fresh scratch profile):
  1. `Error: rename C:\…: Access is denied` while extracting modules (the first run, concurrent with the Linux QA on the same host).
  2. `no required module provides package github.com/grpc-ecosystem/grpc-gateway/v2/runtime` (imported by go.opentelemetry.io/proto/otlp@v1.11.0), on rerun 2.
  - The code is identical to rc.46-dev, whose Windows free path passed in both modes an hour earlier: not an rc.47 regression.
  - Classification so far: an intermittent, pre-existing first-use build defect on Windows (locked files during module extraction and an incomplete module resolution). The exact cause is NOT yet established (candidates: Defender scanning freshly extracted files, concurrent go processes sharing one module cache, nondeterministic module resolution in the adapter build).
- Not done: verdict, QA refs, bare tag, promote, umbrella gitlinks, skill update. The QA scratch installs are still in place for diagnosis.

## v1.0.0-rc.47 PROMOTED (2026-12-03 21:50Z, bashy leg)

- Isolated Windows clean-PATH free-agent check (conductor step): 3 runs in a row with nothing else on the host (load 0.00), each with a fresh scratch profile and module cache. All 3 FAIL: `no required module provides package github.com/grpc-ecosystem/grpc-gateway/v2/runtime` (and `/utilities`), imported by go.opentelemetry.io/proto/otlp@v1.11.0, in the first-use opencode adapter build. With a Defender exclusion on the scratch profile the failure is identical, so it is not AV locking. **Control: the promoted v1.0.0-rc.45 fails identically in the same venue**, so it is pre-existing and not caused by this train's code. Recorded as a known issue: bashy todo 396b108d (p1, no sprint).
- Tier verdict `release/tier-verdicts/ce53ee9e.json` = PASS (darwin native fold; QA substitution recorded), bashy 6922addd.
- QA refs refs/qa/v1.0.0-rc.47/{linux,darwin,windows} at ce53ee9e; bare tag v1.0.0-rc.47; promote.yml run 47210621987 green; the stable release has 28 assets; checksums.txt is identical to the -dev release (630c68c0).
- Umbrella bashy pin: d1aac31fd -> 6922addd (contains the rc.47 line via 4227067b).
- Skill bashy-release kept current (cloudbox 215bf59: lineage lesson, pin cascade, venue, control runs); published, private, verified identical.
- Follow-ups: bashy todo 2923fab0 (`bashy src` should move a pristine checkout to a non-descendant release) and 396b108d (Windows first-use free agent).
- Cleanup: the QA scratch on the macOS host, the Windows gate host and the WSL lanes was removed; the applehv machine was stopped after tier3; the libkrun machine created by the failed rc.46 tier3 attempt was removed; the licensed-gate droplet was retired; the gate-host claim heartbeat was stopped and the claim released. rc.46-dev stays a published pre-release, not promoted.
