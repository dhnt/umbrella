---
id: 1c423b969644
kind: task
title: 'weave: run ends ''failed'' with exit 0, verify passed and commits ahead (cause unknown)'
seq: 3636
status: todo
priority: p2
created: 2026-12-05T03:24:50.367552Z
---

Tooling defect, cause not yet identified (classified 2026-12-04 by the Sprint 794 manager at the director's ruling; not a known muse quirk).

Evidence:
- Sprint 794 run 209 (muse-ember, story 25fadd90): weave status: state failed, exit 0, verify passed, 1 commit ahead, 'auto: committed dirty workspace changes'; the work was complete (reference build, 37/37 PASS, mutate 191/191). The isolation flag was also raised (live checkout changed: yoke, by Sprint 791's merge in the shared umbrella checkout).
- Sprint 794 run 210 (muse-ember, story bd5118ae): state failed, exit 0, verify passed, 1 commit ahead, no isolation flag; the work was complete (38/38, mutate 193/193).
- Sprint 789 run 7 (codex, in that sprint's clone): the same state (failed, exit 0, verify passed, one commit ahead), with the isolation flag raised, per the 794 director.
So it is not tied to one tool, and the isolation flag does not explain it (210 had none).

Next: read weave's terminal-state rule (status says 'working -> submitted (wrapper terminal: exit 0 AND commits ahead)'), and find which condition chose failed for 209 and 210 (logs: weave logs issue-209/210 result.md and the run's events). Fix where the cause is; work in all three runs was preserved by hand (refs/salvage/abandoned-209, -210).

## More cases, 2026-12-04 (Sprint 794)

- run 217 (codex-gpt5.6-sol, story d90bc988): failed, exit 0, verify passed, 1 commit ahead; isolation flag raised (yoke changed by Sprint 791).
- run 221 (codex-gpt5.6-sol, story f3e08b0d): failed, exit 0, verify passed, 1 commit ahead; isolation flag raised (bashy changed in the shared checkout).
Four cases with verify passed across two vendors (muse 210, codex 217 and 221, plus Sprint 789's codex run 7). Run 218 is different: its verify really failed, because it looked in the run's old bashy directory while the delivery was in a worktree.
