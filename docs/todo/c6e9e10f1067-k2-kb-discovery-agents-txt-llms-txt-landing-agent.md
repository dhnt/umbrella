---
id: c6e9e10f1067
kind: task
title: 'K2: kb discovery: agents.txt, llms.txt, landing agent block and server card link /kb; gateway read-only tools kb_search and kb_show so connected vendor assistants read the kb as a tool. Plan docs/sprint-770-plan.md.'
seq: 3414
status: done
priority: p0
labels:
    - onboarding
created: 2026-12-01T17:22:56.760415Z
assignee: claude-fable5.2
sprint: 781
sprint_id: 0d44959a-b00b-521b-bcd3-fec3ea8ffe1e
sprint_title: 'App bridge: bashy as the one connector a vendor assistant needs (find, add and use everyday apps from the chat)'
closed: 2026-12-04T02:01:39.99221Z
closed_by: claude-fable5.2
---

Release freeze venue rule (Sprint 779 conductor, 2026-12-03, binding): do not claim or use the gate host, the Windows host or any other test host or shared machine; run only the targeted unit tests for the directory you changed, on this machine; Windows and Linux runs are owed after the freeze-end announcement and are not yours to run. No merges to any default branch, no pin bumps, no tags, no deploys.

## Owner goal (2026-12-01): one address

"Point humans or agents to https://ai.dhnt.io/ is all we need." So the FIRST line of the landing agent
block, agents.txt and llms.txt is: start at `https://ai.dhnt.io/kb/start-here.md` (the map; bashy
kb/defaults slug `start-here`), then `/kb/index.json`. The server card links the same. `kb_search` and
`kb_show` on the gateway serve the same slugs.
