---
id: 509dc2e1ef3f
kind: task
title: 'weave/sprint: no way to send reviewed work back to its worker (resume of a submitted run does nothing; reject needs a sprint submission)'
seq: 3639
status: todo
priority: p2
created: 2026-12-05T03:40:04.282983Z
---

Tooling gap seen 2026-12-04 in Sprint 794 (R6, story 55f6ace1ef7e, weave run 208, codex). After review the manager needed the same worker to continue in the same workspace with new requirements. Both routes failed:
1. bashy weave start --resume --run 208 --tool codex-gpt5.6-sol --max-runtime 80m (stdin /dev/null): printed nothing, exit 0; run 208 stayed 'submitted'; no agent launched.
2. bashy sprint reject 794 55f6ace1ef7e -m '...': 'sprint reject: story 55f6ace1ef7e has no submitted delivery to reject' (the weave run was submitted, but the story had no sprint submission; weave submission and sprint submission are not linked).
Workaround used: push the delivery to feature branches and file a follow-up story (R6b d88ee6bc). Want: one verb that returns reviewed work to its worker with feedback and relaunches in the same workspace, and resume that either works on a submitted run or refuses with the cause and fix (errors-say-how-to-fix rule).
