---
id: 790c0f68a417
kind: test
title: 'Typical team case: each person a laptop (agy, Claude, Codex) and a phone assistant (Duet, dots, Gemini), group-shaping one starter app from the owner''s team space'
seq: 4058
status: todo
priority: p0
labels:
    - shaping
    - release
    - starters
    - team-space
created: 2026-12-11T06:21:47.846204Z
sprint: 837
sprint_id: f5467ac6-d791-57fd-bfcf-f2cd3bff78f5
sprint_title: 'Every shipped starter works as designed and advertised: start, create, shape, share, today (six starters, one evidence record)'
---

Owner scenario, 2026-12-10: the typical team. Each person has one laptop with bashy, a paired outpost and one of agy, Claude or Codex, plus a phone with a vendor assistant (Claude Duet, dots, Gemini). One of them owns a team space (niwota.info/teamspace/OWNER/GROUP). Can they group-shape the same app?

## State when filed (from records, no fresh run)

- Laptop route: proven with fakes. tests/group-shaping-e2e passes a member's wish through the outpost and the app's site MCP to a candidate the owner approves; Sprint 803 T3 ran three accounts in one room. One member agent stub (Codex) only.
- Phone assistant route: the gateway seat carries chat, room and room card tools. Shaping from the phone assistant needs the app's site MCP URL as a remote connector; no test covers it, and vendor plans differ. The phone browser's wish box (member with edit scope) is the other route.
- Not built or not proven: two people on two outposts shaping one item (b1ad7a71, X2); rebase and re-verify of parallel candidates on approve; a common live view (only the wisher's tab reloads); the hosted /teamspace route on the live site (release-train item of Sprint 803).
- A starter as the shared app also meets d98c51b2 and a6a64fe1 (this sprint, G1).

## Acceptance

One evidence record on the gate host, fakes only, three accounts (owner, two members), the app a shipped starter created by the owner and linked from the team space:

1. Setup by the form-a-team-space runbook as written, by an agent, no person present.
2. Each member files a wish from the laptop through a different vendor stub (agy, Claude, Codex); the owner sees each candidate, approves, and every member reads the new version.
3. Two wishes on the same base at the same time: the second is rebased and re-verified, or refused with the cause and the fix. Never a silent overwrite.
4. A wish from a phone-shaped client named duet, dots and gemini on the gateway seat: passes, or is refused with the cause and the fix (the route that works). The record says which.
5. A non-member is refused; a member with edit but not shape scope gets the request route.
6. Owner's host offline: members get a stated cause, nothing lost.

Each red row gets a root cause before any fix. Rows that stay red are named in the release notes and in the form-a-team-space page as known limits. Reuse tests/group-shaping-e2e and tests/hosted-starters-e2e; no new verifier. Real accounts and live vendor apps are post go-live.
