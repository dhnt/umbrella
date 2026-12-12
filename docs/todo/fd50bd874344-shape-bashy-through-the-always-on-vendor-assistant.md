---
id: fd50bd874344
kind: requirement
title: Shape bashy through the always-on vendor assistants (Duet, Dots, Spark), not only the terminal tools
seq: 4136
status: todo
priority: p1
labels:
    - shapeware
    - vendor-assistants
created: 2026-12-12T03:53:53.629878Z
sprint: 846
sprint_id: 6d737219-a3f7-577c-9839-959ae3e1f27b
sprint_title: 'Shape bashy from vendor assistants: validate the route from Duet, Dots and Spark and add the missing pieces'
---

Owner, 2026-12-11 (goal for the bashy-shaping rounds, Sprints 841/842 onward): start transitioning to testing and using the always-on vendor assistants (Duet, Dots, Spark) for shaping bashy itself, instead of the terminal tools (claude/codex/agy TUIs) only. Each round shapes at least one bashy change end to end from a vendor assistant: the person (or an agent on their behalf in tests) asks the vendor assistant; it reaches bashy through the published front door (MCP / dhnt.io connector); the change is shaped in $BASHY_HOME/src/<repo>, proven by a local src PR, and proposed with shape push --to fork; dhnt/bashy's sdlc PR lane evaluates and merges it. Record per assistant what worked, what blocked, and the gap as a todo (a blocker is a product gap, not a reason to fall back to the TUI). Acceptance per round: one merged change per assistant attempted, or a filed gap with evidence. Related: vendor-assistant integration is P0; the agent is the screen.
