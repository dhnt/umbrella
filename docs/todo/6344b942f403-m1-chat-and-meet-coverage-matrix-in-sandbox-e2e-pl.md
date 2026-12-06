---
id: 6344b942f403
kind: test
title: 'M1: chat and meet coverage matrix in sandbox e2e: place x assistants x store x surface'
seq: 3717
status: done
priority: p0
labels:
    - chat
    - meet
    - e2e
created: 2026-12-05T18:29:43.941411Z
assignee: codex-85af6304
sprint: 795
sprint_id: 5e960a5b-3a65-51be-be6f-12329464a109
sprint_title: Chat and meet between vendor assistants
closed: 2026-12-06T15:27:40.574489Z
closed_by: claude-opus5.5
---

Owner, 2026-12-05: chat and meet between vendor assistants matter more than the Riverside Bikes demo. They are for every bashy user. A user needs them whether the assistants are signed in with the same or different vendor accounts, and whether they run on one laptop or several. bashy supports all the combinations.

The matrix, each cell a sandbox e2e case with fake accounts, no person and no real vendor account, for a chat of two and a meeting of three:
- place: same outpost; two outposts of one owner; outposts of two owners in a circle.
- assistants: different vendors; the same vendor twice with different vendor accounts; the same vendor twice with the same vendor account (two laptops, one sign-in); two instances of the same assistant on one outpost.
The vendor account is not bashy's identity: a seat is agent@outpost (plus the instance where two share a name on one outpost), and no cell may depend on a vendor email.

Pass per cell: every seat sends and reads; each message shows once, attributed to the right seat; a reply is accepted; a seat that is not in the room is refused with the cause and the fix. Cells that fail today are listed with cause, then fixed in the product in this sprint, most common user case first (one person, one or two laptops, two or three assistants). Reuse the Sprint 789 circle-chat gate and its sandboxes; add cells, not a new harness. Depends on 102e70fe (same-owner outposts). The live tests L2 and L3 are the real-account samples of this matrix, not a substitute for it.

## First step: coverage from source (2026-12-05, yoke 228b8d6c, bashy 7144e8ed)

Places: P1 same outpost, P2 two outposts of one owner, P3 two owners. Assistants: A1 different vendors, A2 same vendor different accounts, A3 same vendor same account on two machines, A4 two instances on one outpost. P1 A3 is N/A.

Gate to reuse: bashy tests/circle-chat-e2e TestGate (gate_test.go:124), `bashy dag --file tests/circle-chat-e2e/dag.md` (test-circle-chat-e2e in podman, native, vendor-smoke); cloudboxfake + one bare circle.git; fake owners a, b, c (A and B in circle team); seven cases with fixture identities. The vendor smoke (mcp_smoke_test.go:75) has never run; its side c is owner B's second outpost, the building block for P2.

| cell | chat of two | meet of three |
|---|---|---|
| P1 A1 | partial: one-way send, no reply, no vendor seats (chat_recipient_test.go:54) | partial: fake runners, no three seats each send/read/reply |
| P1 A2 | not covered; expected OK | expected fail if same binding (cause 4) |
| P1 A4 | partial: mb send claude+2 to claude+3, not chat send | partial: one instance seated, the other refused |
| P2 A1-A4 | expected fail (cause 1) | A1 partial (vendor smoke, never run); A2-A4 not covered; expected fail (causes 2, 3) |
| P3 A1 | partial: gate chat once + reply, fixture identities | partial: gate shared meet once, two seats, one way |
| P3 A2/A3 | partial: profile to profile, vendor-agnostic | not covered |
| P3 A4 | not covered: chat labelled by profile | not covered |

Expected failures and causes:
1. P2 chat: yoke pkg/meet/contact_chat.go:66 refuses Peer == Self (fix: 102e70fe).
2. P2 meet: bus.IsRemoteAddress (remote.go:119) treats name@this-host as remote -> roster.go:274 -> send.go:164 relays it (fix: 102e70fe (b)).
3. P2/P3 meet: roster fixed at open; a seat not on it is refused as storeSenderUnseated (shared.go:135-147). Same-owner part in 102e70fe; two-owner rule with the owner (director's recommendation: any circle member's seat may post in a room on that circle's store; a non-member is refused with cause and fix).
4. P1/P2 meet, same binding twice on one host: seats are canonicalised from the binding (roster_test.go:223) and collapse, refused as seated twice (session.go:548-550). Director's ruling: a seat is the agent instance (main-line labels claude, claude+2, stored by UUID), the binding is an attribute; seated twice only for the very same instance; check claude+2@host across hosts.

Nothing in chat or meet keys on a vendor account or vendor email.

Order (approved): after 102e70fe, P2 cells in the gate (reuse side c); P1 three seats with replies; cause 4; P3 joiners after the owner's rule. Every P cell uses vendor-style seat names (claude, codex, agy, muse, with instances), never fixture-sender; still no real vendor account.

## Owner, 2026-12-05: the vendor sign-up email differs from the hub account email

A real case to support and to prove: the outpost's owner is registered with the hub under one email, and the vendor assistant on that outpost is signed up with the vendor under a different email (even a different person's). The vendor email is never registered with the hub, never invited to a circle and never appears in an address. The seat is agent@outpost under the outpost's owner; an invite or a chat between owners names the hub account only.

Add as explicit cells, sandbox and in the owner's live case 2: (a) the assistant's vendor identity differs from the outpost owner's hub email on one side; (b) on both sides; (c) two outposts of one hub account whose assistants use two different vendor emails. Pass: chat and meet work with no step that asks for, stores or compares a vendor email; attribution shows the seat and the hub profile. Anything in the product that asks for the vendor email to match is a defect.

## Triage, 2026-12-05 night (owner's go on the revised plan)

Story 3 of the revised plan, moved back into Sprint 795. Adds two columns: store (bare Git now; an rclone local remote once the room-store interface lands) and surface (CLI, desktop app through stdio MCP, off-host through a fake hub connector). Absorbs the remaining check of 48526f24 (mb send name@host and a shared-room post seen on a second paired sandbox host; the commswire fix is already in bashy). A failing cell is fixed in its owning story, most common case first. Runs on the gate host, never the dev box.
