# Sprint 832: fix all known bugs, cut bashy/outpost rc.50 and one cloudbox train

Created 2026-12-10 by the owner's instruction: review Sprints 819, 826 and 827,
triage and consolidate their stories into one sprint dedicated to known bugs
and the next releases of bashy, outpost and cloudbox. **No features.** 819, 826
and 827 are closed as superseded by this sprint; the only non-bug item (819 A,
the front-door check) moves to Sprint 833, which runs after this release.

## Owner decisions (2026-12-10)

- 4a389561 (coreutils GA39 regression) is in, worked in parallel with the release.
- 26963b72 (403 insufficient_scope for pair-once outposts) is in, on the cloudbox train.
- All open agent-facing applet flag p0s are in this sprint (goal R7).
- POSIX never blocks a release: the 4a389561 fix and the new licensed POSIX
  run (Profile D) run in parallel. rc.50 and the cloudbox train are tagged
  even with known POSIX bugs; those go in the release notes as known limits
  and are fixed for the next release, which follows soon.
- The dev box disk prune (546792e4) is done FIRST, before the POSIX run and the release.
- Releases: bashy + outpost rc.50 and one cloudbox hosted train are authorized
  by this instruction. More releases follow after the shapeware features.
- Staffing: the full fleet; codex and claude, and muse, agy and GLM as appropriate.

## Goals and stories

| Goal | Outcome | Stories |
|---|---|---|
| R0 | Dev box temp prune (first) | 546792e4 |
| R1 | Red mains green (yoke) | f2382040 crossvet, e6d350e2 kb token-lean |
| R2 | Release-blocking regressions | 1fb761a2 chat read vs master hub (yoke), 4a389561 coreutils EPIPE exit |
| R3 | Install, upgrade, connect | 3be4ff82 probe timeout, 701cb4d3 install.ps1, 9c9a0edc defaults upgrade, 75fd73fd shims, 81719f49 OpenCode MCP PATH |
| R4 | S7 suites runnable | 29c01704 team-triage (c59ddf1f folded in if same cause), be9b532f collaboration-e2e, 035f16d2 taas venue |
| R5 | Release tooling | b79bd0e4 signing status UTF-8 |
| R7 | Applets accept documented flags | dd6f0eb5 + 77bb44ae (gh --json, duplicates: one fix, both closed), 0e3b6769 git ls-remote, 3d0c5d62 git log --format, 6b2ab3f7 / 50e60f82 / 8d946dc9 / 5249cf70 ps BSD forms and lstart (one ps story group), c0a87acb + b4d6a538 sed, a30ae906 viewer --help |
| R6 | bashy + outpost rc.50 released | 3f2c16ac |
| R8 | S7 green on rc.50 | b0e7c781 |
| R9 | New licensed POSIX run (Profile D) | 1a2629f8 |
| R10 | cloudbox hosted train | 48af4f0d (+26963b72) |

Dedup: dd6f0eb5 and 77bb44ae are the same defect; one worker fixes it and both
close on the same evidence. The four ps stories are one applet; one worker.

## Order

1. R0 first (conductor or one worker; dev box only, no containers).
2. In parallel: R1, R2, R3, R4, R5, R7, and the cloudbox fix 26963b72.
3. R9 (POSIX Profile D) starts as soon as 4a389561 merges and R0 is done;
   runs in parallel with 4-5.
4. R6: freeze rc.50 after R1, R3-R5, R7 and 1fb761a2 merge (4a389561 only if
   already merged; never waited for); gates, QA on 3 OS (upgrade from
   rc.49 and rc.47), promote.
5. R8: S7 on the rc.50 candidate (gate host recipe in b0e7c781).
6. R10: cloudbox freeze, pre-release gate on the frozen commit (desktop-journey
   e2e at the promoted rc.50), deploy once, live checklist.

## Staffing

| Work | Worker |
|---|---|
| yoke fixes (R1, R2 1fb761a2, R7 gh/git) | codex, claude |
| coreutils 4a389561, ps/sed applets | codex, claude, GLM |
| installer and connect (R3) | muse, codex |
| S7 suites and venue (R4), signing script (R5), viewer --help | muse, agy, GLM (agy stories scoped to about 30 minutes) |
| cloudbox 26963b72 | claude or codex (edits only; build and test on the gate host) |
| R0, R6, R8, R9, R10 | conductor, on the gate host |

Rules for every worker brief: start on current heads (bashy mod drift);
root cause before fix and recorded on the story; a test per fix, and per
flag against the real tool's documented behaviour; no containers or heavy
suites on the dev box (gate host only); no features; Sprint/Story/Story-ID
trailers.

## Acceptance

Every story above closed with its own evidence; yoke crossvet passes for
windows, linux, darwin and aix and its package suite is green; rc.50 is promoted
after its gates (test-bash-gate 86/86 both modes) and QA on 3 OS; S7 is green by
suite name on rc.50; the cloudbox train is deployed with its live checklist done;
the Profile D run and 4a389561 are tracked to closure but gate no release.
