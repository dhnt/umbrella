---
id: cc508de843f1
kind: feature
title: 'T1 Team space recipe and working styles: one skill-script over existing verbs, four style presets, one runbook'
seq: 3772
status: todo
priority: p1
labels:
    - shaping
created: 2026-12-06T17:48:42.695813Z
sprint: 803
sprint_id: 063b166d-6a9a-5f7e-b17d-82aa99782315
sprint_title: 'Team space: A/O/C for any team style'
---

Plan: docs/sprint-803-master-execution-plan.md. Problem: forming a team takes separate verbs for circle, group, room, app share, scopes and autonomy; nothing composes them. Behavior: a Bash# skill-script in bashy examples/team-space composes the existing verbs. Leader side invites emails into a circle, adds them to a group named for the team, opens the room, registers a starter shaped app, shares it with the group and applies a style. Member side extends examples/onboard to accept and run mcp connect. Styles business, family, friends and classmates are YAML presets over edit and shape scopes, approver and autonomy. One kb runbook for any vendor agent, naming which vendor plans can add the connector. No engine change. Verification: the recipe forms a team in the sandbox with fake accounts for each style; T3 runs it.
