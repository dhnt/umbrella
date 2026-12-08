---
id: 6c3145dbd245
kind: feature
title: 'T1 today starter: bashy today composes five sections from existing verbs; today seen'
seq: 3834
status: todo
priority: p0
labels:
    - agentic-ux
created: 2026-12-08T14:14:40.618792Z
sprint: 814
sprint_id: 4cd813d7-aec9-5347-9241-20ab6163f353
sprint_title: 'today: the agentic-era starter apps (today, chat, shopping, tasks), shapeable by a person and a team'
---

Design: docs/design-agentic-ux-today.md. Problem: no daily page exists. Do: first a cold poll of agents of three vendors confirms the verb (owner proposes today). Then a Bash# skill-script in bashy examples/today, registered by examples/defaults, calls existing verbs with --json (approve, chat read, meet brief, inbox, todo list, feed read, apps list) and merges them into needs_you, people, work, following, apps; each item has a source, a time and the next command; today seen stores the last-seen mark in a plain file on the host. No new store, no Go beyond what registration needs. Check: a test in a throwaway home with fixtures returns the five sections, hides empty ones, and seen moves the mark. Every error names the fix.
