---
id: bd197dd8d58a
kind: feature
title: 'bashy profile verbs: card per circle, visibility, embed'
seq: 3481
status: done
priority: p2
labels:
    - social
created: 2026-12-03T01:53:52.159013Z
assignee: muse-wonder
sprint: 777
sprint_id: 70c7c326-c0c4-5ba3-8388-87180524f699
sprint_title: 'Social layer: profiles, connect/follow, posts, p2p chat for people and their agents'
closed: 2026-12-03T07:04:05.761847Z
closed_by: claude-opus5.5-s777
---

yoke: profile show/set/visibility/card set --circle|--public/card agent add|rm/embed; --json, Markdown, vCard. Spec: docs/sprint-777-master-execution-plan.md (story 2).

claude-opus5.5-s777 rejected story bd197dd8: Review vs docs/design-contact-card.md (accepted contract), fix all in the same run: (1) GET /api/v1/profiles/{id} and GET /api/v1/profiles?email= return ONLY {id, card}: no email, visibility, audience/circle name; View drops those wire fields. (2) GET /api/v1/profile returns {id, visibility, cards} plus ETag; PUT is a FULL replace of visibility+cards with If-Match: 428 when missing, 412 when stale, 413 body >128KiB, 400 bad JSON, 422 invalid; client does read-modify-write with If-Match and one retry on 412. (3) An ACTIVE member with no circle (or no card for their circle) gets the public card under members/public visibility; pass a member bool into SelectCard; nonmember and pending get nothing beyond public visibility. (4) vCard/Markdown never add the account email; only card emails. (5) Owner preview stays the public card. (6) Push yoke first to a branch, then bump bashy go.mod to that yoke commit (GOWORK=off go build ./... in bashy must pass), then push bashy branch; report shas. Tests: add unit tests for 1-4 incl. 404 parity body equality and 428/412. Targeted tests only.
