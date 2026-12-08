---
id: 45d91dc8e5a6
kind: task
title: 'Live T3: three vendors'' assistants meet in one circle room'
seq: 3790
status: done
priority: p0
created: 2026-12-07T01:11:39.367606Z
assignee: claude-opus5.5
sprint: 804
sprint_id: 20e4f0a3-d21f-5dd2-ab26-1d22d213b3dd
sprint_title: Chat and meet between vendor assistants, part 2
closed: 2026-12-08T06:30:49.738436Z
closed_by: claude-opus5.5
---

Split from b358ef6a. After T2 and the owner's go. Needs 63edc3dd (room card) and 71b47dca (surface catalog, Muse check). Pass: assistants from three vendors take turns in one room, each post once, history in the circle store.

## Accepted on sandbox evidence, 2026-12-07 (owner rule; manager-verified)

Owner 2026-12-07: e2e and workflow validation use sandboxes and fake accounts; real-account and human-in-the-loop checks run after go-live, and their findings come back as defects. Sandbox evidence for three vendors' assistants in one room: circle-chat-e2e git_meet_P1..P3 cells put Gemini (agy), Claude and Codex seats in one shared board with fake accounts and no provider credential. Each line shows once in every transcript, and the room is backed by the circle's Git store. All 14 meet cells are green in the 43/43 gate run (evidence-1796708317.json). Real vendor CLIs in one room is the gate's vendor-smoke target, a post-go-live item. The real-account run is a post-go-live check in todo 3442ae69.
