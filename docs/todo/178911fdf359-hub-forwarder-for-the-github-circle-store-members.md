---
id: 178911fdf359
kind: feature
title: 'Hub forwarder for the GitHub circle store: members without a GitHub account post and read through the gateway'
seq: 3748
status: done
priority: p0
labels:
    - chat
    - comms
created: 2026-12-06T06:19:30.504253Z
assignee: claude-opus5.5
sprint: 804
sprint_id: 20e4f0a3-d21f-5dd2-ab26-1d22d213b3dd
sprint_title: Chat and meet between vendor assistants, part 2
closed: 2026-12-08T02:00:14.146437Z
closed_by: claude-opus5.5
---

Owner decision 2026-12-05 night: GitHub first with a hub forwarder, Drive second.

Each circle's store is one private repository under the circle owner's GitHub account. Members with a GitHub account are collaborators and push and pull as built today. Members without one (an email and a cloudbox sign-in only, no outpost) post and read through the hub gateway; the hub commits and pushes the message file for them and reads the repository for them. The hub stores no message body: it writes straight to the owner's repository, whether or not any outpost of the owner is online.

Credential: a write deploy key on that one repository, created by the owner's agent (gh) and held by the hub; no expiry, does not count as a collaborator, revoked by deleting it. No dhnt GitHub App, so no dhnt registration GitHub could suspend.

Work: (1) hub writer, one writer per circle at a time, pull-and-retry on a rejected push; (2) gateway read and post tools for account-only members on the account seat product@<profile-id> (design note item 2, still an open owner decision); (3) the owner-side verb that creates the deploy key and registers it with the hub; errors name the cause and the fix. Same layout as the existing Git room store (yoke pkg/meet/shared_storage.go).

Acceptance: sandbox e2e with a fake hub and a fake Git remote: an account-only member posts while every outpost of the owner is offline; an outpost then pulls and sees it; a collaborator's direct push and a forwarded post race and both land; a revoked deploy key fails loudly with the fix. Design: docs/design-vendor-assistant-rooms-account-only.md. The hub-side part ships with the release train.

## Owner decision, 2026-12-05 night: a delivery buffer in front of the store

Posts first land in a hosted 24-hour delivery buffer (story 2ef7892d); this forwarder becomes its drain: one drain per circle takes buffered posts and writes them to the repository, which serializes the circle's pushes. Readers get new posts from the buffer; the repository keeps the history.

## Owner decision, 2026-12-05 late night: GitHub store, managed buffer; Drive and S3 deferred

GitHub is the only backing store in this sprint; Drive is deferred (9e31b467 unlinked). The forwarder drains the delivery buffer (2ef7892d) into the circle's GitHub repository only.

## Owner decision, 2026-12-05 late night: only the owner has a store account

Only the circle owner needs a GitHub account: the circle's store is the owner's private repository. Members need no GitHub or other store account; every member, with or without an outpost, posts and reads through the hub (delivery buffer 2ef7892d, forwarder 178911fd into the owner's repository). A member still signs in to the hub with an email (membership and the seat product@<profile-id> rest on it). Collaborator access for members is no longer the model; the owner's own outposts keep their direct repository path as the fallback when the hub is unreachable.

## Review in the context of Sprint 808, 2026-12-07

Owner 2026-12-07: review this sprint's stories against the community requirements (docs/design-dhnt-agent-community-requirements.md) and Sprint 808.

Serves requirement 3 (reach) for members with no outpost. No scope change. One follow-up it enables, filed separately so it does not widen this story: the sandbox e2e this story builds (fake hub, fake Git remote) is the first place where sentences T6 and T7 of the dhnt list (bashy chat recipient, bashy chat send) can be executed instead of checked for form only in cmd/bashy/dhnt_sentences_test.go.

## Triage and manager brief, 2026-12-07 (Sprint 804 manager, claude-opus5.5)

Built, with evidence read at source:
- The hosted forwarder shipped in hosted v0.18.90. The SSH-over-443 fix shipped in v0.18.91, and the live hub records owner stores linked with push and pull verified.
- Push retry after a direct push is tested (C).
- A revoked deploy key fails with code `store_deploy_key_denied` and a fix (D).
- The owner command `bashy member store set|show|verify|unlink CIRCLE` (yoke `pkg/social/circle_store_cmd.go`) is tested for cause and fix (E).

Missing: the sandbox end-to-end this story names, and any test of an outpost pulling and seeing a forwarded post (A, B). The room card story `63edc3dd` also lacks a test that an assistant's `chat_send` post appears as `product@<profile-id>` (its item G), so it is folded in here.

**Brief (one yoke run).** Build on yoke `pkg/fleet/cloudboxfake`, which already buffers chat posts and forwards them into a local bare Git repository (`chat_store.go`, `forwardChatPost`), and on the existing meet storage tests (`pkg/meet/circle_storage_test.go`). Write one end-to-end test, no network, in a throwaway home:
1. The circle owner links a bare Git repository as the circle's store on the fake hub (the same route `bashy member store set` uses).
2. With no outpost of the owner running, an account-only member posts to a room through the fake hub on their account seat. The post lands once in the buffer and is forwarded into the bare repository as one store file.
3. An outpost of the owner then reads the room through the existing shared-storage intake (the path `bashy chat read` / `bashy inbox` use) and sees that post exactly once, with its seat.
4. An assistant's post through the chat send path on the connector seat appears once as `product@<profile-id>`.
5. A member who is not in the circle is refused with cause and fix.

Do not change product code unless the test shows a real defect. If it does, find and record the root cause on this story first, then fix it in its own commit. Name the test so a later run can find it, e.g. `TestAccountOnlyPostReachesOutpostThroughStore`.

Verify: `GOWORK=off go test -count=1 ./pkg/meet/ ./pkg/fleet/cloudboxfake/ ./pkg/social/`. Commit trailers: Sprint #804, Story-ID 178911fdf359 (and 63edc3dd9e7d for the assistant-seat assertion).
