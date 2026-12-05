---
id: abbad5cb9e0f
kind: test
title: 'L1: live test, the Shape button on a served shaped site sends a visitor''s request to the designated store'
seq: 3709
status: todo
priority: p0
labels:
    - live
    - shaping
    - site
created: 2026-12-05T18:04:44.993103Z
sprint: 795
sprint_id: 5e960a5b-3a65-51be-be6f-12329464a109
sprint_title: Shape button to the director, shown on Riverside Bikes
---

Owner, 2026-12-05: independent of Sprint 794's Riverside Bikes flow; any small shaped site will do.

A shaped site is served through the shipped website layer and the outpost; a real browser (bashy browser, live mode) opens the page as a visitor with no account, uses the Shape panel to send a request, and the request arrives in the designated store: the visitor room held in the circle's private Git repository. Nothing dispatches work from it.

First, at source: whether the panel has a control that calls site_request (Sprint 794 R8 added the tool; if the panel has none, that is the first gap, fixed here as the smallest change); where the room's messages are stored when the circle has Git storage.
Depends on todos 176ec492 (the served site does not start or register its site MCP) and 8f2f0458 (outpost apps add lacks the MCP port): fix those first, in this sprint.

Pass: one request sent from the page appears once in the store with the visitor marked as anonymous; a second request inside the rate limit window is refused on the page with a plain reason; with visitor questions off the control is absent or refused and nothing is stored; the seven shaping tools refuse the same visitor. Evidence and failure rule as L2.
