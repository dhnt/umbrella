---
id: b73916128690
kind: bug
title: 'The today starter cannot be shaped: its base contract declares no effect cap, so every candidate fails verification'
seq: 4085
status: done
priority: p1
labels:
    - starters
    - shaping
created: 2026-12-11T08:28:50.971724Z
assignee: claude-fable5.2-s837
sprint: 837
sprint_id: f5467ac6-d791-57fd-bfcf-f2cd3bff78f5
sprint_title: 'Every shipped starter works as designed and advertised: start, create, shape, share, today (six starters, one evidence record)'
closed: 2026-12-11T11:09:47.518503Z
closed_by: claude-fable5.2-s837
---

Found by the Sprint 837 six-starter run on the gate host, 2026-12-11 (hosted-starters e2e, branch c08bbe76, evidence /srv/s837/hse/evidence-001908.log, row starter=today step=shape FAIL). A wish on the installed today app produces a candidate (agent codex stub, a rename in view.json), and verify fails with verdict detail: 'the base contract declares no effect cap; an uncapped run proves nothing'. The five other starters pass the same row (wish, verify, preview, approve, live read, undo). bashy commit 81254087 ('starters: shaping contract (effect cap) and a build-and-test check') gave artisan, professional, storefront, household and club their cap; examples/today was not included (to confirm at source: examples/today/shaped.json and its contract or checks). Expected: today carries the same shaping contract and check as the other starters, and its row passes. Second defect seen on the way (error quality): over the site MCP, shape_verify answers only 'shape: verification failed' and shape_show for the same candidate returns an empty result to the owner; the verdict detail was only visible through the CLI (bashy shape show APP ID --json). The MCP answer should carry the verdict detail and the next command.
