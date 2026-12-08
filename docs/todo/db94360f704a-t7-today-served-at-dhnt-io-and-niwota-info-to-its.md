---
id: db94360f704a
kind: feature
title: T7 today served at dhnt.io and niwota.info to its signed-in owner, by reference
seq: 3840
status: todo
priority: p1
labels:
    - agentic-ux
created: 2026-12-08T14:14:43.917526Z
sprint: 814
sprint_id: 4cd813d7-aec9-5347-9241-20ab6163f353
sprint_title: 'today: the agentic-era starter apps (today, chat, shopping, tasks), shapeable by a person and a team'
---

Depends on T2. Public contract only here; the hosted half is filed in the hosted store against it. Expected: a signed-in owner opening either address gets their today, read from their own machine by the single-object read the profile page uses; the team's is at niwota.info/teamspace/OWNER/GROUP. The hosted plane stores no app data: with the owner's machine offline the page shows only open approvals and says the machine is offline. Done when merged to dev and verified on the gate host; it ships with the next release train. Check: sandbox test with a fake owner online and offline; a test asserts nothing from today is persisted on the hosted side.
