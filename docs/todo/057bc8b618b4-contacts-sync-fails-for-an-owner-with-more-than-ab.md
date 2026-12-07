---
id: 057bc8b618b4
kind: bug
title: 'contacts sync fails for an owner with more than about 10 members: profile lookups burst into the hub''s per-IP limit and stop at the first 429'
seq: 3767
status: done
priority: p1
labels:
    - chat
created: 2026-12-06T16:57:31.402239Z
assignee: claude-opus5.5
sprint: 795
sprint_id: 5e960a5b-3a65-51be-be6f-12329464a109
sprint_title: Chat and meet between vendor assistants
closed: 2026-12-07T01:03:45.609561Z
closed_by: claude-opus5.5
---

Found 2026-12-06 in the Sprint 795 live T1 setup (dev box, owner with 22 members): every bashy contacts sync failed with 'cloudbox: (HTTP 429): rate limit exceeded'.
Root cause (product defect, client): sync looks up one profile per member back to back (hub log: bursts of GET /api/v1/profiles at ~8/s from one IP); the hub's contact-profile limit is 60/min per client IP with a burst of 10 (contact_profiles.go profileViewer), so the 11th lookup gets 429 with Retry-After, and the client (yoke pkg/social Client.doH) failed on the first 429. Every rerun restarts the burst, so the sync never completes; all machines behind one public IP share the bucket.
Fix: the social client retries a rate-limited GET after the hub's Retry-After (capped at 10 s, at most 8 retries, context-aware); writes are never retried. Test: TestClientPacesRateLimitedReads.
