---
id: 0a8bb9d7f27f
kind: test
title: 'M6: Pilot bashy through Muse on every verified surface'
seq: 3560
status: wontfix
priority: p2
reporter: muse
created: 2026-12-04T14:19:51.93478Z
sprint: 786
sprint_id: ee0d607f-8a2b-5a7c-bbcf-4c86021eb0da
sprint_title: 'Meta Muse pilot: bashy gateway behind Muse'
closed: 2026-12-06T08:33:45.231074Z
---

Backlog; depends on M4. The R6-analogue live pilot, same checklist as 783 O3 / 785 R6, muse account. FINDINGS: strategy under test (owner): the vendor agentic tool is the UI on any platform; bashy is the only tool required for third-party integration ('bashy is all you need'). Muse surfaces available to pilot (M1 verifies): terminal TUI (primary daily driver), headless 'muse exec', MSP-embedded via 'muse serve' if a host UI exists; there is NO muse desktop/mobile/browser surface to pilot - record that as the surface result rather than substituting the Meta AI app. Pair-first is part of the journey (785 R2): start from an unpaired account, confirm the one-clear-next-step answer, pair the outpost with cloudbox, then connect. Owner does consent clicks only (OAuth sign-in, custom-server acknowledgement, approvals). SCOPE: from muse, discover and add one third-party app through bashy alone (owned starter sites allowed as fixtures, plus one genuinely third-party app as in O3), run it with a real human approval executed once on the paired host, exercise kb/inbox/todo through the bashy skill as the daily-driver path, and repeat the hosts-tool verification per surface piloted. ACCEPTANCE: a dated result per surface recorded in the catalog with levels per R7's L0-L5 ladder (level_note carries approval-by-capability and third-party-app results, not new levels); failures recorded with the concrete blocker, never worked around by hand-editing config the pilot was supposed to prove unnecessary.

## Triage, 2026-12-04

Rescoped to close on automated evidence, as Sprint 785's R6 did. Acceptance: (1) the real-executable install sequence with Muse in a throwaway home, on every system M1 verified; (2) Muse's profile passing the shared suite (M4); (3) one third-party app added and used through bashy alone, by the suite's fixture app. Not claimed: what a live Muse session shows on the owner's account. That is an optional check after go-live, recorded in the catalog when someone does it.

## Closed, 2026-12-06

Closed wontfix, 2026-12-06: not required to set Muse up as a person's primary interface to bashy (owner review of Sprint 786; plan section 'M2 result and rescope, 2026-12-06'). No work was done. Setup is proven by the real-executable checks on M2 (676c08bd0974) and M3 (77268b53b1d9); a separate pilot run adds no setup fact.
