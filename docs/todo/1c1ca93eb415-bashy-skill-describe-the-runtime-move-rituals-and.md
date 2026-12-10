---
id: 1c1ca93eb415
kind: enhancement
title: 'bashy skill: describe the runtime, move rituals and long sections to on-demand pages'
seq: 4024
status: done
priority: p2
labels:
    - skill
created: 2026-12-10T20:25:20.145179Z
assignee: claude-fable5.2
sprint: 835
sprint_id: 1982f398-c952-5aa0-a90e-45c59bb55f4c
sprint_title: 'Cut agent-facing overhead: hints, MCP tool list, skill text'
closed: 2026-12-10T23:51:25.975241Z
closed_by: claude-fable5.2
---

Measured 2026-12-10: skills/bashy/SKILL.md is 23,976 bytes (about 6,000 tokens). Its frontmatter description, which every tool loads always, is about 1.1 KB and contains a routine: open every session with four commands, close with a fifth. The body repeats it ("If you remember three verbs from this page, remember those") and carries long sections on agent-ready sites, a person's apps and the browser that most tasks never need.

Why change: the Freehand study found that frontier models do worse and cost more under prescriptive prompts, and better with a short description of the runtime; weaker models do better with structure. dhnt runs both.

Smallest change:
1. The always-loaded description becomes one or two sentences of fact: what bashy is, and the one command that lists what this host offers.
2. SKILL.md keeps only description: what exists and how to discover it. Routines become stated facts with their reason (this host keeps notes from earlier sessions, read with kb search; messages wait in inbox), not orders.
3. The long sections move to the existing reference/ and recipes/ folders, which already load only on request.
4. The session routine stays available as one recipe page that a brief for a weaker worker can cite.

Evidence before shipping: compare the current and the trimmed skill on a small agent-bench set with one frontier and one mid-tier model; a change to text the model sees ships only with that result.

Side finding for the dev box owner: the user-level instruction file still carries an old ycode block describing commands that the current ycode says are gone.

Guideline (owner, 2026-12-10): the UNIX philosophy. Self-contained, composable, optional; bashy enforces no form on any project. Background: docs/ref-freehand-2026-12.md.

Owner, 2026-12-10: ship on the tests alone; the model comparison was not run. Delivered on bashy main 8d21df4a.
