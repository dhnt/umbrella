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
