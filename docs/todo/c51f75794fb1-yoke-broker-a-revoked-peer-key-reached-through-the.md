---
id: c51f75794fb1
kind: task
title: 'yoke broker: a revoked peer key reached through the cloud satellite gets 403, not 401 (unreleased regression; blocks the next bashy release). Found 2026-12-01 by the cloudbox release e2e llm-door (''a revoked peer''s credential stops working'': expected 401, got 403) with umbrella bashy head; baseline 2026-11-25 (bashy 28b6b9f3) passed this check. ROOT CAUSE: yoke c47be359 (Sprint 739, offers through gated apps) added ''|| coopauth.ArrivedViaCloud(r)'' to the status choice in Broker.ServeHTTP, so ANY authorize error on a request carrying the cloud forwarded header becomes 403, including an invalid/revoked bearer token; peercmd.go documents revoke -> 401. Released bashy v1.0.0-rc.41 (yoke 89fc8e423b54) does not contain c47be359, so production is unaffected. CLASS: product defect (yoke). FIX: keep 403 for errPeerNotShared, peer member refusals and the no-token via-cloud member path (authorizeOfferMember); an invalid or revoked presented token stays 401 whether or not it arrived via cloud. Add a broker unit test for both. The current hosted release is not affected (the code is bashy''s door).'
seq: 3411
status: done
priority: p1
labels:
    - bug
    - release
created: 2026-12-01T16:05:37.887384Z
sprint: 767
sprint_id: 4c0e3cf7-4b86-59d3-ae49-0c077e352ddf
sprint_title: 'One world: a mesh of vendor agent UIs on cloudbox/bashy for chat, collaboration and group shaping'
closed: 2026-12-02T09:04:04.54087Z
closed_by: claude-opus5.5
assignee: claude-opus5.5
---
