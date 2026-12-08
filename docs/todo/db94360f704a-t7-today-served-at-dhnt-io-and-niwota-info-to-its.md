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

Rescoped with the owner 2026-12-08: today is (1) the main entry when a person is signed in at dhnt.io or niwota.info (the signed-in root shows their today), and (2) the starter view when a person in a vendor assistant asks it to connect to dhnt.io: the hosted gateway's instructions and next_steps lead with a today tool that returns dhnt.today/v1 and a ui://dhnt/today MCP App card. Content is read from the owner's outpost through the existing gateway route by running bashy today --json there; with no outpost or the machine offline it shows only hosted coordination facts (open invitations, open approvals, buffered room posts) with limited=true and says so. Stores no app data. Team version at niwota.info/teamspace/OWNER/GROUP is T2's; the route exists from 813 S5. Ships in hosted v0.18.93.
