---
id: 3f2c16ace696
kind: task
title: 'R6 rc.50 release: bashy + outpost frozen, gated, QA''d and promoted'
seq: 4012
status: todo
priority: p0
labels:
    - release
created: 2026-12-10T18:15:08.756767Z
sprint: 832
sprint_id: 4225137f-3c67-57cd-a679-1699688b4076
sprint_title: Fix all known bugs and cut bashy/outpost rc.50 + cloudbox train (no features)
---

After R1-R5 merge (red mains, regressions, install/connect bugs, S7 suites, release tooling, applet p0s): freeze rc.50 on a release branch in bashy (and outpost's matching tag); release gates on the gate host (bashy dag test + test-bash-gate 86/86 both modes, sealed); dist + receipt; draft; tag; ONE release.yml run; QA on 3 OS (Linux, macOS, Windows) including upgrade from rc.49 and rc.47 with install.ps1 under *>&1; tier verdict; promote; merge the release branch into main --no-ff. Release credentials only on the gate host (/root/.dhnt-publish). POSIX NEVER blocks this release (owner 2026-12-10): freeze once R1, R3-R5, R7 and 1fb761a2 are merged; include 4a389561 only if already merged, otherwise list GA39 (diff/grep/tty exit 1 on EPIPE with SIGPIPE ignored) as a known limit in the release notes. R9 (Profile D) runs in parallel and gates nothing. The same holds for the cloudbox train. Another release follows soon. Owner go for the tag is asked through bashy ask. No features in the candidate.
