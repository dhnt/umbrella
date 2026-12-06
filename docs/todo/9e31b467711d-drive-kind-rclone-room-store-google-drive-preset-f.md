---
id: 9e31b467711d
kind: feature
title: 'Drive kind: rclone room store, Google Drive preset first, a folder per circle'
seq: 3613
status: assigned
priority: p1
labels:
    - comms
created: 2026-12-04T22:44:53.668723Z
assignee: codex-9b722181
---

Follow-up to Sprint 789 (owner decision 2026-12-04): a conversation across outposts or owners keeps its messages in hub storage the parties own. Sprint 789 delivers a Git repository as the first choice. Add a folder on the circle owner's online drive as a second listable choice per circle: same room directory, one file per message named by message id, push and pull from each host. Acceptance: the Sprint 789 end-to-end delivery case passes with a fake drive folder as the storage; storage choices are listed, none hardwired. See docs/sprint-789-master-execution-plan.md.

Owner, 2026-12-05 (evening): for chat between the owner's own machines the owner prefers a Drive folder or S3-compatible storage over a GitHub repository, and deferred setting a GitHub owner store. The first same-owner live test therefore waits on one of these two stores. Recorded only; not started.

Design recorded at the owner's word, 2026-12-05 (evening). The Drive folder is the store for a personal circle (family, friends, the owner's own machines).

- Default: the circle owner shares the folder with the members by their Google account email, as editors. Drive's own share list says who may read and write, removing a person removes one name, and the list matches the circle's member list. This is the same model as collaborators on the GitHub store.
- Option, off by default: "anyone with the link" as editor, for a casual group. The owner turns it on explicitly and is told what it means: the link is the key, anyone it is forwarded to can read and write, one person cannot be removed without turning the link off for everyone, and membership cannot be checked from the store.
- Prove first, before any other work on this story: that a member's assistant can read and write a folder shared by another account through the Google sign-in bashy already has. Google's narrow per-file permission shows an app only the files it created or the user opened with it, so a folder shared by someone else may not be visible; the broad permission is restricted and reviewed by Google. The result decides whether a member needs an extra step to join. Not yet tested.
- Any Google account works, not only Gmail addresses.

## Triage, 2026-12-05 night (owner's go on the revised plan)

Story 5 of the revised plan. Source read: the room store calls Git-only helpers (yoke pkg/meet/shared_storage.go: feed.PutGitStoreFile, feed.VisitNewGitStoreFiles); yoke pkg/feed already has a Sink interface with an rclone backend (sink_rclone.go) and bashy provisions rclone (external/rclone), which speaks Google Drive and S3. Order: (1) the proof above (a member reads and writes a folder another account shared); (2) a room-store interface with Git and rclone implementations, one layout; (3) Drive sharing by named Google account. S3 (6457c353) reuses step 2.

## Owner decision, 2026-12-05 night: two store kinds

Store kinds are two, consistent with each other: git (any Git remote: GitHub, GitLab, self-hosted, a repository on the owner's own outpost) and drive (an rclone remote with a provider preset: Google Drive, OneDrive, Dropbox, the owner's own S3-compatible service, WebDAV). For a user's own service: one repository or one folder PER CIRCLE, no encryption. Only the dhnt default store (dhnt's S3) uses one bucket with a folder per circle and encryption on the machines before upload, always on. This story builds the drive kind: the room-store interface with the rclone implementation, the Google Drive preset first (the shared-folder proof stays the first step), other presets after their own share step is proven.

## Owner decision, 2026-12-05 night: writes go through the hub (option A)

A member with no outpost posts through the hub gateway, and the owner's outpost may be offline; a satellite is ruled out for chat and the hub never stores a message body. Decided (owner, option A): the hub's hosted runner writes the message file straight into the circle owner's Drive folder, whether or not any outpost of the owner is online. The hub stores nothing; it holds only the owner's revocable Google token.

- Scope: `drive.file` only (non-sensitive in Google's classification: no annual restricted-scope security assessment). The token reaches only files the dhnt app created; the owner revokes it from their Google account at any time.
- Consequence of `drive.file`: the app sees only files written through the dhnt OAuth client. So the room folder is created by the app, and every writer uses that client: the hosted runner, and each outpost's rclone remote (configured with the dhnt client, not rclone's default). A file a member adds by hand in the Drive web UI is invisible to the room. Named sharing by Google account remains the way a member reads the folder directly.
- Rejected: B, an encrypted outbox on the hub (needs an exception to the no-body rule); C, members writing to Drive themselves (needs a Google account, the GitHub barrier again) stays available to members who have one, through the same client; D, satellite.
- To prove in the first step, with the shared-folder proof: the hosted runner writes into a folder the app created while every outpost is offline, and an outpost then reads it through its rclone remote on the same client.

## Owner decision, 2026-12-05 night (later): GitHub first with a hub forwarder, Drive second

Supersedes the ordering above for personal circles. The GitHub store comes first: one private repository per circle under the owner's account; members without a GitHub account post and read through the hub, which writes with a deploy key on that repository (story 178911fd). Only the owner needs a GitHub account. This story becomes the second store, for owners without GitHub and circles that share files.

Amends option A above: the hub writes to Drive with the OWNER'S OWN Google Cloud project (bring your own project, the existing `bashy google` custom command over gws, bashy examples/google), not a dhnt registration, so no dhnt registration Google could suspend and no Google review. Add to the proof step: whether a refresh token from the owner's project outlives Google's 7-day limit for projects in Testing mode (gws personal mode), else the owner's project moves to Production (no review for `drive.file`).

## Owner decision, 2026-12-05 night: a delivery buffer in front of the store

The same hosted 24-hour delivery buffer (story 2ef7892d) sits in front of the Drive store; the hub's Drive writer drains it into the owner's folder.

## Owner decision, 2026-12-05 late night: GitHub store, managed buffer; Drive and S3 deferred

Deferred and unlinked from Sprint 795 by the owner. The rclone room store code that landed (yoke 6f0041f2, drive kind in bashy member store) stays; it is not a supported, live-proven path until this story is picked up again.
