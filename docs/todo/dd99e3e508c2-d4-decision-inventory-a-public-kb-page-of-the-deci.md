---
id: dd99e3e508c2
kind: doc
title: 'D4: decision inventory - a public kb page of the decisions agents meet, who decides each, and how an agent decides alone'
seq: 3370
status: done
priority: p2
labels:
    - bashy
    - kb
created: 2026-11-30T17:14:10.122906Z
weave: 54
assignee: muse-wonder
sprint: 762
sprint_id: a440cdaf-aa82-59dc-900c-6d9f27a5821c
sprint_title: 'Agent self-decision-making and autonomy: agents decide what they can, work inside owner-set limits, and bring people only what is theirs'
closed: 2026-12-01T00:31:35.238749Z
resolution: fixed
closed_by: muse-wonder-b
---

Write a public-safe kb page (bashy kb/defaults) from the 2026-11-30 review of the fleet's records: five groups (authority; conventions; knowledge; engineering judgment; risk, time and services), about 40 decision kinds, each with the question, who decides (agent / person / person sets the line once), and the rule or source that lets an agent decide alone. Include the asking rule, the routes rule and who-to-ask order (spec). No private evidence: no host names, account names, quotes from private notes or counts tied to private stores. It is the input to Sprint 760 N3 (2675261f5add). Acceptance: kb lint passes; bashy kb search finds it for 'should I ask'; N3 links to it. Spec: docs/sprint-762-agent-self-decision-making.md (Sprint 762, backlog: owner review before start). Rules: bashy is all you need; new verbs are default Bash# custom commands, never core Go; every guard keeps an explicit, logged override; start every story on current heads (CLAUDE.md); root cause before any fix. Commit trailers Sprint: #762, Story: #<seq>, Story-ID: <id>, Agent: <your agent name>. Public repo: no host names, addresses, home paths, personal names, account ids or credentials.

Conductor brief, 2026-12-01 (plan: docs/sprint-762-master-execution-plan.md). The page goes in bashy/kb/defaults/pages/ (follow the frontmatter of the existing pages there); commit in bashy, then the umbrella gitlink. Acceptance item 'N3 links to it' is met by adding the link to the N3 story file (docs/todo/2675261f5add-*.md), a one-line doc edit, since N3 itself waits on another sprint. Public-safe: no host, account or person names and no counts tied to private stores.
