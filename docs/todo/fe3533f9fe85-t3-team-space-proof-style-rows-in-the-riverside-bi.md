---
id: fe3533f9fe85
kind: test
title: 'T3 Team space proof: style rows in the Riverside Bikes lane and three accounts in one room'
seq: 3774
status: assigned
priority: p1
labels:
    - e2e
created: 2026-12-06T17:48:45.507609Z
assignee: codex-gpt6-sol
sprint: 803
sprint_id: 063b166d-6a9a-5f7e-b17d-82aa99782315
sprint_title: 'Team space: A/O/C for any team style'
---

Plan: docs/sprint-803-master-execution-plan.md. Behavior: add style rows beside aoc in agent-bench packs/riverside-bikes/seats.yaml with the same seats, flat roles, fake accounts, controlled model and nobody present. Extend bashy tests/circle-chat-e2e from two owners to three accounts in one room, including a member who joins late. Gate host only. A red row is a gap in generic A/O/C support: record its root cause and file it as a Step 2 story from the plan; do not patch per style. Verification: every style row and the three-account case pass with fixture-name evidence; existing rows and existing circle-chat-e2e and group-shaping-e2e cases stay green by name.

## Manager brief, 2026-12-07: two runs, then the gate host

**Run A (agent-bench):**
- Add style rows `business`, `family`, `friends` and `classmates` beside `aoc` in `packs/riverside-bikes/seats.yaml`, reusing the rehearsal bindings: controlled model, stand-in harness, nobody present.
- Flat roles per the plan's style table (`docs/sprint-803-master-execution-plan.md`): who has `edit` or `shape`, who approves, and the autonomy level. Express each as the T1 recipe's style preset (`bashy/examples/team-space`), not as new runner logic.
- If the runner must learn something to apply a style, keep it minimal and generic, and test it. If it would need a co-approver, stop that row and record it red with its root cause: that is the plan's Step 2 item 2.
- Existing rows stay byte-identical.

**Run B (bashy):**
- Extend `tests/circle-chat-e2e` from two owners to three accounts in one room, including a member who joins after the room opened.
- The plan predicts the late joiner fails: a room's roster is fixed at open, and there is no join verb. If so, record the red case with its root cause as the plan's Step 2 item 1, and do not patch it per test.
- Existing cases stay green by name; the evidence JSON records each case.

The proof runs only on the gate host's Linux lane, with fixture-name evidence; the dev box only compiles. Trailers: Sprint #803, Story-ID fe3533f9fe85.
