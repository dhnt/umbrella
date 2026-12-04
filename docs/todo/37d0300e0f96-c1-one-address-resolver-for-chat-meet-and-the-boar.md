---
id: 37d0300e0f96
kind: feature
title: 'C1: One address resolver for chat, meet and the board'
seq: 3583
status: done
priority: p0
labels:
    - comms
reporter: claude-fable5.2
created: 2026-12-04T18:04:01.293525Z
assignee: codex-9b722181
sprint: 789
sprint_id: df772eb5-2f82-5608-92a6-4361f87feaaa
sprint_title: 'bashy chat and meet: one conversation path (room first, one resolver, one inbox)'
closed: 2026-12-04T23:14:14.00027Z
closed_by: claude-fable5.2
---

One function answers who a name is: a local fleet agent, a contact from the contact book (name, profile id or email, seat from the card), or unknown with one next step. chat, meet and mb call it; no surface keeps its own rules. No new naming: the existing entity references. Acceptance: table test (local agent, contact, both, unknown, ambiguous); existing addressing tests for mb and meet unchanged and green. Depends on C0. Repositories: yoke, bashy.

## Triage, 2026-12-04

Absorbs todo 39e36a8a770b (2026-11-20: @NAME is the one addressing form for meet, mb send, chat steer and item comments, resolved through one roster). That todo is closed as a duplicate of this story; its three layers (address, resolver, carrier chosen by locality) are this story plus C2. The resolver returns the existing entity references (uuid, slug, relative-path name) and invents no naming. It decides who a name is, never what they may do: the relation comes from the hub's stamp at the Sprint 788 gate.

## Rescope, 2026-12-04 (second)

Owner note, 2026-12-04: an invalid recipient fails out loud. When the resolver answers unknown, not in the circle, or membership ended, the calling verb exits non-zero, sends nothing, and prints a stable cause code with the skill-script an agent runs to fix it (add or invite the contact). Add these cases to the table test.

## C0 result, 2026-12-04

C0 result: smaller than written. The board and rooms already share `bus.ResolveRecipient` (yoke/pkg/bus/recipient.go). This story adds the contact book (`contacts` book: email, profile id, unique display name; seat steward or owner) as a source of that function and makes `bashy chat send` call it; it does not write a second resolver. It also fixes a defect found by reading: `bus.IsRemoteAddress` accepts an email as `name@host`, so a contact's email asks the session roster first, against the function's own comment. Reproduce as a failing test, record the cause, then fix the order. Existing board and room addressing tests stay unchanged.
