---
id: a67c0b9385bb
kind: bug
title: 'D0: otel - the local collector service has failed to start since about 2026-11-22 (bashy otel serve exits ''go: go.mod file not found'')'
seq: 3366
status: todo
priority: p1
labels:
    - otel
    - bashy
created: 2026-11-30T17:02:14.541697Z
sprint: 762
sprint_id: a440cdaf-aa82-59dc-900c-6d9f27a5821c
sprint_title: 'Agent self-decision-making: agents decide what they can, ask the right party, and bring people only what is theirs'
---

Observed 2026-11-30 on the dev box: the supervised service runs bashy otel serve and exits 1 with 'go: go.mod file not found in current directory or any parent directory'; bashy otel --help fails the same way from every directory tried. The collector store holds partitions for 2026-11-21..22 only, so traces since then exist only in the local span spool, which keeps about 5 hours. Impact: the planned self-learning loop treats OTel as the primary training source; none is being kept. Likely the same family as bbbb3b54a44e (first-use adapter and source checkout not refreshed when the binary changes) and cbce9995d70e (embedded adapter extracted without its Go source), not yet proved. Root cause before any fix (CLAUDE.md): name the failing step, check the venue, bisect against the binary update around 11-22, record the cause here.
