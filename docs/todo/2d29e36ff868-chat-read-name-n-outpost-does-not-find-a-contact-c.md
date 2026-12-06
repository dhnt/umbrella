---
id: 2d29e36ff868
kind: bug
title: chat read NAME+N@OUTPOST does not find a contact chat whose roster stores instance/<uuid>@OUTPOST
seq: 3743
status: done
priority: p2
labels:
    - chat
created: 2026-12-06T04:46:09.12236Z
assignee: codex-9b722181
sprint: 795
sprint_id: 5e960a5b-3a65-51be-be6f-12329464a109
sprint_title: Chat and meet between vendor assistants
closed: 2026-12-06T08:55:26.063685Z
closed_by: claude-opus5.5
---

Sprint 795 gate cell git_chat_P2_A4 (bashy run 25 root cause): send stores instance/<uuid>@OUTPOST in the room roster, but bashy chat read claude+2@OUTPOST filters the roster by the literal label, so the second instance cannot read or reply by its label. Both spellings must resolve to the same seat (bus instance resolution) for read and reply. Edge case (two instances of one assistant across outposts); not on the GitHub same-owner path.

## Gate #5, 2026-12-05 ~22:00 PST (bashy 89be0d3e, yoke ab3f48d8)

yoke 0c24ebfb made read and reply work; the cell still fails on display only: matrix_test.go:264 expected the Git chat line from claude+2@circle-b, got the speaker instance/<uuid>@circle-b. Remaining: show the live instance label (claude+2@HOST) as the speaker when the instance is known, the UUID otherwise. Edge case; not on the GitHub same-owner or two-owner path.
