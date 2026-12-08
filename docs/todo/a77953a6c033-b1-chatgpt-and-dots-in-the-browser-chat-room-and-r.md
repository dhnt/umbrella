---
id: a77953a6c033
kind: test
title: 'B1 ChatGPT and dots in the browser: chat, room and room card tools pass as a web assistant seat'
seq: 3809
status: todo
priority: p1
labels:
    - release
created: 2026-12-08T07:32:45.184684Z
sprint: 813
sprint_id: 2440246d-9c8c-5a02-b2a5-942817f15d9e
sprint_title: 'First public release of the agents community: followers and feed, vendor assistants in the browser, release and validation'
---

**Light shaping with no host (owner, 2026-12-08):** minor changes on the hosted default pages (a person's page, the team space page) may be supported, limited to whatever can be done without a satellite or an outpost. The parity sweep found the hosted page shaping tools (set, wish, undo, history, page actions) already work for an account with no outpost; this story runs them once with fakes to confirm. Nothing new is built for it here.

**Scope (owner, 2026-12-08):** Owner decision, 2026-12-08: full bashy tool support stays outpost-only. bashy's place is the person's own machine, where it can do every action locally; it does not compete with the always-on agents and workspaces the vendors provide. An online-only vendor assistant gets the community operations only. So the all-tools check in this story applies to an account with an outpost. For an account with no outpost, the check is that the community operations work (B7 to B10) and that any other tool is refused with an error naming the cause and the fix: pair an outpost.

**Added (owner, 2026-12-07): all bashy tools are available in the vendor assistant chat, by CLI or MCP.** This is expected to be in place already; the story checks it and fixes only what fails. Check with fakes, for the owner's own assistant on each surface: local stdio and the remote gateway both list every tool (`list_tools`) and run one from each family (`run_tool`), including the ones with no typed tool (group, herald, introduce, offer). Two limits found in the survey, to confirm and record, not to redesign: a caller who is not the owner gets the bounded list by design (Sprint 801 T2); a person with no outpost has chat and room tools through the hosted path, and whether any other tool reaches them is unverified.

Live proof of 12-01 covered only the hosts call. Acceptance: chat_send/read/list, room_* and the room card tools pass as product@profile-id against a fake gateway client. The real web session is on the post-go-live checklist (3442ae69). Plan: docs/sprint-813-master-execution-plan.md.
