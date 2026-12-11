---
id: db0e4553e698
kind: feature
title: Starter app for the artisan, the craft-led creator of the agentic era (bashy examples/artisan)
seq: 3632
status: done
priority: p1
labels:
    - showcase
    - starter
created: 2026-12-05T02:17:32.380281Z
assignee: claude-fable5.2-s837
sprint: 837
sprint_id: f5467ac6-d791-57fd-bfcf-f2cd3bff78f5
sprint_title: 'Every shipped starter works as designed and advertised: start, create, shape, share, today (six starters, one evidence record)'
closed: 2026-12-11T06:31:30.367049Z
closed_by: claude-fable5.2-s837
---

Owner, 2026-12-09: the influencer of the agentic era is the artisan, in Dan Koe's sense. An artisan is a craft-led creator whose audience comes from their body of work and taste, not from attention or brand deals, who sells their own offers and owns their stack. This todo, first filed for a one-person creator shop (podcaster, YouTuber, TikToker, vlogger), is rescoped as the artisan starter: the starter app for that breed of influencer.

Owner decisions, 2026-12-09:
- v1 scope: body of work, the artisan's own offers (product, commission, session), follow, and an agent-readable /artisan.json with a request API that returns a dhnt.order/v1 receipt like the storefront's POST /api/orders. No online payment.
- Built KISS in bashy examples/artisan, the same shape as the storefront starter (S4 132b48e36ed8, Riverside Bikes): an independent Go module, all content as data in studio.json.
- Timing: built on a bashy branch now, merged to bashy main only after rc.49 is cut (examples/ is compiled into the binary).

Out of scope for v1, left to shaping or later: payment, newsletter sending, a feed, bashy today integration, a buyer recipe in examples/apps, and the public spec, conform and gate run.

Kept from the original note: the later public spec/conform/gate run uses the same method as Riverside Bikes (a public shapeware spec folder, behaviour only, built and shaped by agents, judged by conform, the Sprint 794 lanes reused) and waits for Riverside Bikes to have one published, reproducible run. Settle with the owner first: the repository, and whether one person holds all three seats (owner, admin, contractor). Future input: more sophisticated shop versions take behaviour from open-source e-commerce projects as specs only, never source, with a licence check first and no non-permissive code.
