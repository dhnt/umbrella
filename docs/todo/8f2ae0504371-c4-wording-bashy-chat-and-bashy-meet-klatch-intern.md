---
id: 8f2ae0504371
kind: doc
title: 'C4: Wording: bashy chat and bashy meet; klatch internal only'
seq: 3585
status: done
priority: p2
labels:
    - comms
reporter: claude-fable5.2
created: 2026-12-04T18:04:04.124404Z
assignee: claude-fable5.2
sprint: 789
sprint_id: df772eb5-2f82-5608-92a6-4361f87feaaa
sprint_title: 'bashy chat and meet: one conversation path (room first, one resolver, one inbox)'
closed: 2026-12-05T01:20:12.748797Z
closed_by: claude-fable5.2
---

Help text, tool descriptions, kb pages and the bashy skill say bashy chat and bashy meet. The word klatch does not appear in agent- or user-facing text; package, file and config names keep it. No verb is removed or renamed. Acceptance: a test over the generated help and tool descriptions finds no klatch; the kb pages for chat and meet read correctly cold. Depends on C2. Repository: bashy.

## C0 result, 2026-12-04

C0 result: small, and no longer waits on C2. The backend's name is in no command help and no Go error message, and `bashy chat` help does not mention it. Change only: the kb pages and the skill line that present the backend as bashy's own chat; add the kb page for chat and meet; keep one test that generated help and tool descriptions do not carry the name. The backend's own example adapter and tool registry entries keep their name.
