---
id: d2c0b17fc082
kind: feature
title: T2 today is a shaped app for a person and for a team
seq: 3835
status: done
priority: p0
labels:
    - agentic-ux
created: 2026-12-08T14:14:41.153287Z
assignee: claude-opus5.5
sprint: 814
sprint_id: 4cd813d7-aec9-5347-9241-20ab6163f353
sprint_title: 'today: the agentic-era starter apps (today, chat, shopping, tasks), shapeable by a person and a team'
closed: 2026-12-08T17:58:24.044664Z
closed_by: claude-opus5.5
---

Depends on T1. Do: register today as a shaped app (shaped.json, contract) so its card is generated from the manifest and its full view is a page; bashy shape wish today works for one person. The same app opens for a group as the team space app (group key, existing team-space starter and working style); a person's shaping sits on top of the team's. Reuse the one shaping workflow keyed by audience, as the profile page does; no new workflow or tool. Check: sandbox test with two fake members: one shapes their own today, the team shapes its own; neither changes the other; undo restores each.


Accepted 2026-12-08 (manager): merged bashy 748e8bed (run #86). TestTodayWishKeepsTeamCopy (person and team shape independently, acceptance flow 2) passes on main.
