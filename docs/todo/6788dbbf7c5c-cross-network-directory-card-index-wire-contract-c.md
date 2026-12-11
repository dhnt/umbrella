---
id: 6788dbbf7c5c
kind: task
title: 'Cross-network directory: card index wire contract, client and verbs'
seq: 4107
status: todo
created: 2026-12-11T18:55:17.51045Z
sprint: 841
sprint_id: 1e560767-6907-5f29-88f6-cfd036687928
sprint_title: 'Social creators: bridge to the agentic home'
---

Story 6. Public wire contract for an opt-in signed card index (apps, recent works, posts per network) and a search query (name, id, handle, topic, app kind, updated since); yoke pkg/social client; bashy publish/search verbs; artisan and submissions republish on change; reader verifies the signature. Acceptance: fake-hub tests; follower view from the index alone with the outpost offline; bad signature refused; private fields never in search. Hub implementation is a separate hosted-plane story. Spec: docs/research-social-creators-bridge.md (Backlog sprint: stories).

Amended 2026-12-11 (owner, R10 published apps): the contract also carries published-app fields per app (domain, region or locality, institution, audience, license, display-only terms) and the search filters on them, so an assistant can find for example a college tracker for one named high school.
