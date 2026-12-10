---
id: abbad5cb9e0f
kind: test
title: 'L1: live test, the Shape button on a served shaped site sends a visitor''s request to the designated store'
seq: 3709
status: wontfix
priority: p0
labels:
    - live
    - shaping
    - site
created: 2026-12-05T18:04:44.993103Z
sprint: 797
sprint_id: 455dfa19-e0e1-5945-8e7b-2457d28f106d
sprint_title: Shape button, decision page and Riverside Bikes live tests (moved out of Sprint 795)
closed: 2026-12-10T16:46:40.897373Z
---

Owner, 2026-12-05: independent of Sprint 794's Riverside Bikes flow; any small shaped site will do.

A shaped site is served through the shipped website layer and the outpost; a real browser (bashy browser, live mode) opens the page as a visitor with no account, uses the Shape panel to send a request, and the request arrives in the designated store: the visitor room held in the circle's private Git repository. Nothing dispatches work from it.

First, at source: whether the panel has a control that calls site_request (Sprint 794 R8 added the tool; if the panel has none, that is the first gap, fixed here as the smallest change); where the room's messages are stored when the circle has Git storage.
Depends on todos 176ec492 (the served site does not start or register its site MCP) and 8f2f0458 (outpost apps add lacks the MCP port): fix those first, in this sprint.

Pass: one request sent from the page appears once in the store with the visitor marked as anonymous; a second request inside the rate limit window is refused on the page with a plain reason; with visitor questions off the control is absent or refused and nothing is stored; the seven shaping tools refuse the same visitor. Evidence and failure rule as L2.

## First step at source (2026-12-05, read-only)

- The panel has the control: bashy examples/shaping/website/template/public/shaping.js
  `renderRequestBox` ("Ask the site admin", "Send question") calls the site
  MCP tool `site_request`; it is rendered only when the site opts in
  (site.json `"visitor_questions": true`, info.questions). No panel gap.
- Where it is stored: bashy internal/agentos/mcp_site.go `siteRequest` picks
  the first admin (stable profile-ID order) from the outpost's contact book
  (`book.Load`, members admitted by the app's edit scope) and calls
  yoke pkg/meet/visitor_room.go `SendVisitorQuestion`. That opens a
  dedicated visitor room (not a contact chat) in the circle shared by the
  serving profile and that admin, saves the post locally, and writes one
  file per message into the circle's Git store (`feed.PutGitStoreFile`,
  `storeMessagePath(room, post)`). The admin's outpost admits it on its next
  inbox pass (`authorizeVisitorRoom`).
- Consequence for the live test: the admin must be a contact (another
  profile) in a circle with Git storage, and the serving profile and the
  admin must differ (`serving == recipient` is refused). With one account
  and no contacts, site_request has no admin and refuses. L1 therefore
  needs the same second account as L2.
