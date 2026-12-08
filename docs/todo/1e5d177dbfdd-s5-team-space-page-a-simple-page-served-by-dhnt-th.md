---
id: 1e5d177dbfdd
kind: bug
title: 'S5 Team space page: a simple page served by dhnt, the index into the group''s app'
seq: 3830
status: done
priority: p1
labels:
    - release
    - parity
created: 2026-12-08T08:05:46.806348Z
assignee: claude-opus5.5
sprint: 813
sprint_id: 2440246d-9c8c-5a02-b2a5-942817f15d9e
sprint_title: 'First public beta of the agents community: followers and feed, vendor assistants in the browser, release and validation'
closed: 2026-12-08T13:49:53.284309Z
closed_by: claude-opus5.5
---

bashy prints a /teamspace link (profile show --group G --url) that the hosted side does not serve; the parity sweep found the route only in the test fake, while Sprint 803 listed it as a release-train item. First establish whether a page is already built and waiting. Owner: it is a simple single-page app served by dhnt, and the hosted default pages are the index into a full app on a satellite or a third-party host, not the app. Minimum: one page for a group in the leader's circle showing the group and its room and linking to the group's shared app; light shaping covers the index only. Ships on the release train. Plan: docs/sprint-813-master-execution-plan.md.
