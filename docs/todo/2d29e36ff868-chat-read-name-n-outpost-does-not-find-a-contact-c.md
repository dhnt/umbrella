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
closed: 2026-12-06T10:46:21Z
closed_by: claude-opus5.5
---

Sprint 795 gate cell git_chat_P2_A4 (bashy run 25 root cause): send stores instance/<uuid>@OUTPOST in the room roster, but bashy chat read claude+2@OUTPOST filters the roster by the literal label, so the second instance cannot read or reply by its label. Both spellings must resolve to the same seat (bus instance resolution) for read and reply. Edge case (two instances of one assistant across outposts); not on the GitHub same-owner path.

## Gate #5, 2026-12-05 ~22:00 PST (bashy 89be0d3e, yoke ab3f48d8)

yoke 0c24ebfb made read and reply work; the cell still fails on display only: matrix_test.go:264 expected the Git chat line from claude+2@circle-b, got the speaker instance/<uuid>@circle-b. Remaining: show the live instance label (claude+2@HOST) as the speaker when the instance is known, the UUID otherwise. Edge case; not on the GitHub same-owner or two-owner path.

## Reopened 2026-12-06 (conductor)

Closed too early on unit evidence. The circle-chat gate at yoke 77b24deb (bashy bc5a26b1, gate host, podman) still failed
git_chat_P2_A4: `expected Git chat line "P2_A4 chat hello" from claude+2@circle-b, got "instance/<uuid>@circle-b"`.
Root cause (product): fix a0a2738f covered owned-outpost chat only; the store path dropped from_party on send and intake
and printed the raw from_seat. Fixed in yoke eba5accd with TestContactChatShowsSenderInstanceLabel. Closes when the gate
cell passes at the pinned head.

Correction, same morning: the cause above was wrong. eba5accd changed the store-path display and broke P3_A4
(cross-owner cells expect the instance address); reverted in yoke daf8da6b. P2_A4 never failed on display: its check
required the stored post's `from` to be the label address, while owned-outpost chat stores the stable instance address
and carries the label in from_party. Classified as a test defect; the gate assertion now requires the instance address
plus a matching from_party UUID and label (bashy cf70758e). Two attempts so far on this cell.

Closed 2026-12-06 ~02:50 PST: circle-chat gate on the gate host (podman, image s795-circle-chat:1) at bashy cf70758e,
yoke daf8da6b, outpost df4b512: exit 0, every case PASS including git_chat_P2_A4, git_chat_P3_A4,
buffer_two_owners and buffer_member_without_outpost.
