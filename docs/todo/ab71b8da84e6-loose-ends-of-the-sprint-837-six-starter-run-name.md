---
id: ab71b8da84e6
kind: task
title: 'Loose ends of the Sprint 837 six-starter run: name the default commands skipped offline, correct the ''registered from the source pin'' wording, cut the table''s run time'
seq: 4096
status: todo
priority: p2
created: 2026-12-11T16:33:09.060719Z
sprint: 840
sprint_id: 42ec1208-34cc-56ef-b213-4955c13dc4f0
sprint_title: 'Team shaping across vendors: the typical team (A owner, B and C members, one vendor each) group-shapes one starter app, row by row'
---

Left open when Sprint 837 closed (evidence /srv/s837/final7 on the gate host, bashy 525d4a47).

1. Offline, bashy bashy-defaults apply skips 21 of 71 default commands because their scripts are not in the binary. The six starters are not among them. The 21 are not named anywhere. Name them in the command's output and decide per command: embed, or leave network-only with a stated reason.
2. The defaults script prints 'registered from the source pin' when the copy it used is the one embedded in the binary. Say which source was used.
3. tests/hosted-starters-e2e takes about ten minutes for 31 rows. Find the repeated setup (per-row install and build) and share it, without merging rows or dropping a named result. Target: the six-starter table under six minutes on the gate host.
4. A missing toolchain with the source present gives a message without the fix. Give the cause and the next command, as the missing-source case does since 525d4a47.

Acceptance: each item fixed with its own commit, or closed with the recorded reason; the six-starter table green on the gate host after the change.
