---
id: 8894796975ed
kind: task
title: 'POSIX shell release gate: the private harness still validates and transfers the shell engine as the umbrella ''sh'' submodule (qiangli/sh), but bashy''s engine is now the qiangli/bash module (umbrella path ''bash''). validate-transfer-approval.sh check_gitlink/check_submodule_commit sh, plus the transfer/build scripts, reject any approval whose sh_commit is the bash engine commit (bashy rc.42 candidate: bash 1e0f072d; umbrella sh gitlink 7a7a1b0f is a stale separate repo). The 2026-11-26 approval record had the same mismatch (sh_commit 5c52281f vs sh gitlink 7a7a1b0f). Needed: the harness learns the bash path (approval field sh_commit keeps its name or becomes bash_commit), reviewed in the private harness, then the release gate runs on the frozen candidate. Owner approved running the gate on the final rc.42 candidate (2026-12-01). Blocks rc.42 promotion.'
seq: 3421
status: todo
priority: p0
labels:
    - release
    - posix
created: 2026-12-01T18:43:00.136158Z
sprint: 770
sprint_id: 197a5dd2-41c4-5e21-a619-fb8dc8667075
sprint_title: 'Easy onboarding P0: free first agent and one kb everywhere (ai.dhnt.io/kb = bashy kb = GitHub = local)'
---


RESULT (2026-12-01): licensed shell gate PASS on bashy 84271b3e, arm shell-release-20261201-rc42-r1: 493 TPs, pass_group 493, blockers 0, caps 0, runner failures 0, manual 0; identical by TP name and result code to the s561 baseline (same 70 PASS-group non-PASS codes). Harness 27b94ec, approval a304789->7bfbd2e (cloudbox dev). Venue note: the first dag invocation failed at local build-sh because the candidate checkout sat inside an umbrella worktree whose go.work names unhydrated siblings; production builds standalone, rerun with GOWORK=off (the gate had not started). Teardown: scripts/audit-teardown.sh reports run-bashy-arm/run-gnu-arm MISSING because it audits the full paired campaign, while the release shell gate dispatches only the bashy arm directly (tooling mismatch, follow-up); retrieval + checksum verification passed, droplet 625350840 deleted explicitly by ID (doctl, ephemeral team).
