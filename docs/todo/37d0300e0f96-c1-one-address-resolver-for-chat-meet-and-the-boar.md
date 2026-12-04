---
id: 37d0300e0f96
kind: feature
title: 'C1: One address resolver for chat, meet and the board'
seq: 3583
status: todo
priority: p1
labels:
    - comms
reporter: claude-fable5.2
created: 2026-12-04T18:04:01.293525Z
sprint: 789
sprint_id: df772eb5-2f82-5608-92a6-4361f87feaaa
sprint_title: 'bashy chat and meet: one conversation path (room first, one resolver, one inbox)'
---

One function answers who a name is: a local fleet agent, a contact from the contact book (name, profile id or email, seat from the card), or unknown with one next step. chat, meet and mb call it; no surface keeps its own rules. No new naming: the existing entity references. Acceptance: table test (local agent, contact, both, unknown, ambiguous); existing addressing tests for mb and meet unchanged and green. Depends on C0. Repositories: yoke, bashy.
