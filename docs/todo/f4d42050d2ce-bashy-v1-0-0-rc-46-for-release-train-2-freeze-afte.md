---
id: f4d42050d2ce
kind: task
title: 'bashy v1.0.0-rc.46 for release train 2: freeze after Sprint 740, gates once on the frozen commit, one GitHub build, QA tier verdict, hosted gate approval, promote'
seq: 3495
status: todo
priority: p0
labels:
    - release-train
created: 2026-12-03T16:29:00.034262Z
sprint: 779
sprint_id: 0d57f46c-8e6a-5398-85a0-2ca1fdb75012
sprint_title: 'Release train 2: hosted v0.18.88 (Sprints 767, 772, 777, 778, 740) + live checks'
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
