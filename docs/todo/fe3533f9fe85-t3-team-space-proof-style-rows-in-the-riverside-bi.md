---
id: fe3533f9fe85
kind: test
title: 'T3 Team space proof: style rows in the Riverside Bikes lane and three accounts in one room'
seq: 3774
status: todo
priority: p1
labels:
    - e2e
created: 2026-12-06T17:48:45.507609Z
sprint: 803
sprint_id: 063b166d-6a9a-5f7e-b17d-82aa99782315
sprint_title: 'Team space: A/O/C for any team style'
---

Plan: docs/sprint-803-master-execution-plan.md. Behavior: add style rows beside aoc in agent-bench packs/riverside-bikes/seats.yaml with the same seats, flat roles, fake accounts, controlled model and nobody present. Extend bashy tests/circle-chat-e2e from two owners to three accounts in one room, including a member who joins late. Gate host only. A red row is a gap in generic A/O/C support: record its root cause and file it as a Step 2 story from the plan; do not patch per style. Verification: every style row and the three-account case pass with fixture-name evidence; existing rows and existing circle-chat-e2e and group-shaping-e2e cases stay green by name.
