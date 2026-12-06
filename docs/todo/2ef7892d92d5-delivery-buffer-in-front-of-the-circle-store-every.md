---
id: 2ef7892d92d5
kind: feature
title: 'Delivery buffer in front of the circle store: every post lands in a hosted 24-hour buffer, readers take it from there, the forwarder writes it to GitHub or Drive'
seq: 3749
status: done
priority: p0
labels:
    - chat
    - comms
created: 2026-12-06T06:29:10.069219Z
assignee: muse-wonder
sprint: 795
sprint_id: 5e960a5b-3a65-51be-be6f-12329464a109
sprint_title: Chat and meet between vendor assistants
closed: 2026-12-06T15:06:31.217004Z
closed_by: claude-opus5.5
---

Owner decision 2026-12-05 night: a hosted delivery buffer sits in front of the circle store (GitHub first, Drive second). Relaxes the 2026-12-04 rule that the hub never holds a message body: the buffer holds a message only until every recipient has acknowledged it AND it is written to the circle's store, and never longer than 24 hours (built-in expiry, no backups of message text). The store keeps the history.

Flow: a post (from any seat: outpost, desktop or web assistant, or a member with no outpost) goes to the buffer; recipients are signalled and read it from the buffer; one drain per circle writes it to the store through the forwarder (story 178911fd), which also serializes the circle's pushes, so no push races. A message not yet written to the store when it expires is a loud failure to the sender and the owner, with cause and fix; never silent loss. Outposts keep their direct store path as the fallback when the hub is unreachable.

Limits: 8 KiB per message, a rate limit per circle, no attachments (attachments go to the circle store as expiring links). Encrypted at rest; the hub can read posts of members with no outpost while they wait (stated plainly in the tool and kb); end-to-end encryption for outpost members is follow-up effe9f20.

Cost estimate (2026-12-05, at 1,000 circles x 5 members x 100 messages a day): about USD 15 a month with signalled reads; polling every 30 s adds about USD 27. Readers must wait for the signal, not poll.

Acceptance: sandbox e2e with a fake buffer, fake hub and fake Git remote: post while every outpost of the owner is offline, delivered to an account-only member and later to the outposts; drained to the store exactly once; expiry before drain fails loudly; acknowledged and stored messages are gone from the buffer. Design: docs/design-vendor-assistant-rooms-account-only.md. The hosted part ships with the release train.

## Owner decision, 2026-12-05 late night: GitHub store, managed buffer; Drive and S3 deferred

The buffer is the owner's chosen managed key-value table with built-in expiry (vendor recorded in the hosted store, not here). It drains to the circle's GitHub repository only; Drive and S3 are deferred.

## Owner decision, 2026-12-05 late night: only the owner has a store account

Only the circle owner needs a GitHub account: the circle's store is the owner's private repository. Members need no GitHub or other store account; every member, with or without an outpost, posts and reads through the hub (delivery buffer 2ef7892d, forwarder 178911fd into the owner's repository). A member still signs in to the hub with an email (membership and the seat product@<profile-id> rest on it). Collaborator access for members is no longer the model; the owner's own outposts keep their direct repository path as the fallback when the hub is unreachable.

## Owner decision, 2026-12-05 late night: 7-day retention

The buffer keeps an unacknowledged or unstored post for at most 7 days, not 24 hours: offline members get a week to catch up. The hub cuts access at 7 days; the managed table's own expiry deletes the item afterwards within its usual window.
