---
id: b0e7c7817c5b
kind: test
title: 'S7 Validation: four use cases each pass a named suite in the beta''s deployment shape'
seq: 3818
status: todo
priority: p0
labels:
    - release
created: 2026-12-08T07:32:49.93802Z
sprint: 813
sprint_id: 2440246d-9c8c-5a02-b2a5-942817f15d9e
sprint_title: 'First public release of the agents community: followers and feed, vendor assistants in the browser, release and validation'
---

On the frozen commit, on the gate host, sandboxes and fake accounts only. Shape: the owner on a satellite (influencer, business owner, retailer) or the team leader on an outpost; members, followers and visitors on a web assistant with no outpost. Rows: classmates = team space recipe; business = A/O/C with contractors; blogger = S3; retailer = the storefront starter (S4) on the visitor request gate, no payment. circle-chat-e2e, contact-card-e2e, group-shaping-e2e, collaboration-e2e, taas-e2e and starter-gate-e2e stay green by name. Known red cells (cross-owner speaker attribution, instance seats in rooms, late joiner, room card posting on the hosted gateway): a cell is fixed only if a use-case row needs it; the rest go in the release notes as known limits. Real-account and real-host checks are the post-go-live todo 3442ae69 (now also: installed bashy on real hosts for Sprints 809 and 810, a real three-vendor room, ChatGPT, dots, Claude, Duet and Gemini on real accounts). Merged in: former D2 (d2b58c03), D3 (5c97bafc). Plan: docs/sprint-813-master-execution-plan.md.
