---
id: 3a6b46718c22
kind: feature
title: 'T2 Team space default link: always-on team page by the personal page path, with a redirect to a hosted app'
seq: 3773
status: todo
priority: p1
labels:
    - shaping
created: 2026-12-06T17:48:44.135814Z
sprint: 803
sprint_id: 063b166d-6a9a-5f7e-b17d-82aa99782315
sprint_title: 'Team space: A/O/C for any team style'
---

Plan: docs/sprint-803-master-execution-plan.md. Owner 2026-12-06: a team space starts initialized at niwota.info/teamspace/ as the team counterpart of the personal niwota.info/page/, is the default link and always on, and the owner can point it at a satellite-hosted app. First read how Sprint 782 serves the personal page and confirm teamspace is the same path with a group key, not a new mechanism; record the finding here before any code. Then the recipe initializes the page and prints the link; a redirect or embed setting like profile embed points it at an outpost or satellite app. The hosted route is filed on the hosted side against the public wire contract and ships with the release train. Verification: sandbox e2e with a fake hub serves the team page and follows the redirect.
