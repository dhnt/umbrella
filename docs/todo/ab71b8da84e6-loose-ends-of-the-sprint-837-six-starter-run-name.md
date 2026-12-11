---
id: ab71b8da84e6
kind: task
title: 'Loose ends of the Sprint 837 six-starter run: name the default commands skipped offline, correct the ''registered from the source pin'' wording, cut the table''s run time'
seq: 4096
status: done
priority: p2
created: 2026-12-11T16:33:09.060719Z
assignee: claude-opus5.5-s840
sprint: 840
sprint_id: 42ec1208-34cc-56ef-b213-4955c13dc4f0
sprint_title: 'Team shaping across vendors: the typical team (A owner, B and C members, one vendor each) group-shapes one starter app, row by row'
closed: 2026-12-11T20:46:44.95157Z
closed_by: claude-opus5.5-s840
---

Left open when Sprint 837 closed (evidence /srv/s837/final7 on the gate host, bashy 525d4a47).

1. Offline, bashy bashy-defaults apply skips 21 of 71 default commands because their scripts are not in the binary. The six starters are not among them. The 21 are not named anywhere. Name them in the command's output and decide per command: embed, or leave network-only with a stated reason.
2. The defaults script prints 'registered from the source pin' when the copy it used is the one embedded in the binary. Say which source was used.
3. tests/hosted-starters-e2e takes about ten minutes for 31 rows. Find the repeated setup (per-row install and build) and share it, without merging rows or dropping a named result. Target: the six-starter table under six minutes on the gate host.
4. A missing toolchain with the source present gives a message without the fix. Give the cause and the next command, as the missing-source case does since 525d4a47.

Acceptance: each item fixed with its own commit, or closed with the recorded reason; the six-starter table green on the gate host after the change.

## Closed, Sprint 840 (2026-12-11)

Evidence (one record, frozen candidate): gate host /srv/s840/cand10, fakes only; bashy 7830c0ca, yoke 973e5fbd, ycode 69dd1aaf, outpost 65c2d9d1 (all on origin main). Runner rc=0 'PASS hosted starters across vendors' (1070 s); six-starter table ROW PASS=29, NOT_APPLICABLE=2, other=0; unit lanes green on the same candidate (gateway incl. phone-guest tests, autonomy and preview, club incl. CLI against the candidate binary); yoke pkg/shape/..., pkg/fleet, pkg/webconsole green at 973e5fbd; outpost internal/agent grant and site MCP tests green at 65c2d9d1.
1. Fixed (bashy 58246941): offline apply names every skipped command and its reason; embed-or-network decision per command listed in the commit (two embed candidates: film-lipsync, animate-prerendered; the rest stay network-only). Follow-up decision only.
2. Fixed (bashy 0b2702cf): the defaults script says whether it used the source pin or the copy embedded in the binary.
3. Not met, closed with the recorded reason: the table's time is verification, not repeated setup. Each shape_verify, shape_approve and shape_undo runs the candidate's build-and-test check with a fresh Go cache by design (about 25 s); the team and copy blocks added about a dozen. Runner cap 25 min, scenario 24 min, --cpus=12 (bashy 16d3c63e, 825a5a57); full run now 1070 s. Cutting below six minutes needs a verifier cache change, an owner decision; the inner loop is addressed by backlog story 5a55ddc3 (row filter, branch unit lane).
4. Fixed (bashy f63e8194 + conductor 8095b77a): a missing Go toolchain names the cause and the provisioning command; another missing tool is not blamed on Go.
Pre-existing, not caused here: examples/defaults tests fail at 525d4a47 on the gate host, filed ccd5c0cb.
