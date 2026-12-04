---
id: c1c4bad32138
kind: requirement
title: 'No terminal step for people: approval paths for bashy update and Needs-you'
seq: 3610
status: todo
priority: p1
labels:
    - agent-first
created: 2026-12-04T21:36:56.875062Z
---

Owner rule 2026-12-04: no agent assumes a person opens a terminal and types
a command (bashy kb page "bashy is for agents", section "No terminal step
for people"; umbrella CLAUDE.md).

Gaps found the same day:
1. `bashy update` (examples/update) is "for humans": it refuses agent
   sessions unless BASHY_UPDATE_ALLOW_AGENT=1 and tells people to run it from
   their own terminal. Wanted: the agent requests the update, the person
   approves through bashy (Needs-you / approve), and the install proceeds
   with the override logged. The real hazard it guards (replacing the shell
   the agent runs in) is handled by an atomic swap, a pre-swap smoke run of
   the new binary and a kept backup, not by a terminal.
2. The board's Needs-you alert shows a read-only viewer "the shell line that
   answers it" (`bashy approve allow ...`). Wanted: an approval control or a
   link for the person; shell lines are for agents.
Plan before building: both touch approval semantics (discuss scope first).
