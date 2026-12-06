---
id: 6457c3532e80
kind: feature
title: 'dhnt default store: one S3 bucket, a folder per circle, encrypted on the machines'
seq: 3726
status: todo
priority: p1
labels:
    - chat
    - meet
    - storage
created: 2026-12-05T20:49:06.918745Z
---

Owner, 2026-12-05. The store for chat and meet across outposts is a listable choice per circle, supported in this order:
a) GitHub private repository: every member is required to have a GitHub account (collaborator on the owner's repository). Built (Sprint 789).
b) Google Drive folder of the circle owner: every member has a Google account. Not built; existing follow-up.
c) S3-compatible object storage: for members with neither. This story.

Consequence for story a6a63589 (a member takes part with no GitHub account, by a per-outpost repository key): under (a) the GitHub store requires an account, so that design is not needed for GitHub; it is parked, not coded. The need it served is met by (c).

Why S3-compatible fits: a room is a directory of messages, one file per message, which maps to one object per message with no change of layout; the circle owner can hand a member a narrowly scoped, time-limited grant, so a member needs no account with the provider; any compatible service works.

Prices, fetched 2026-12-05 from the providers' public pricing pages:
- Cloudflare R2 (developers.cloudflare.com/r2/pricing, page dated 2026-10-30), verified: storage USD 0.015 per GB-month; Class A operations (writes and ListObjects) USD 4.50 per million; Class B (reads) USD 0.36 per million; no egress charge; free each month: 10 GB-month, 1 million Class A, 10 million Class B; usage rounds up to the next billing unit.
- Backblaze B2 (backblaze.com/cloud-storage/pricing and /transaction-pricing), verified: storage from USD 6.95 per TB per month, first 10 GB free (the transaction page still shows an older USD 0.005 per GB); egress free up to three times average stored data, then USD 0.01 per GB; upload, download and list calls (classes A, B, C) free for pay-as-you-go.
- AWS S3 Standard: NOT VERIFIED. The rate tables on the pricing pages are script-rendered and could not be read. Verified there only: 100 GB per month of transfer out free, aggregated across AWS services; DELETE requests free. Commonly cited list rates (storage about USD 0.023 per GB-month, writes and lists about USD 0.005 per 1,000, reads about USD 0.0004 per 1,000, transfer out about USD 0.09 per GB) are from memory and must be confirmed in the AWS console or calculator before any figure is published.

Worked example, one busy circle: 5 seats, 1,000 messages a day, 2 KB each, every machine checking for new messages once a minute. Per month: 60 MB stored, 30,000 writes, 120,000 reads, 216,000 list calls, 240 MB read back.
- R2: inside the free tier (246,000 Class A of 1 million free; 120,000 Class B of 10 million; under 10 GB): USD 0. Past the free tier the same use is about USD 1.11 of Class A plus USD 0.04 of Class B.
- B2: USD 0 (under 10 GB; calls free; egress within the allowance).
- AWS S3 at the unverified rates: about USD 1.30, of which about USD 1.08 is the list calls; about USD 0.45 with a check every five minutes.
Text costs almost nothing to store or move; the cost is in checking for new messages, and attachments would change the storage and transfer lines.

To settle before any code (owner decisions):
1. Who owns the bucket. The circle owner's own bucket keeps the rule that the hub never holds a message body, but asks a non-technical owner for a storage account. A bucket dhnt provides is easiest but means dhnt holds bodies, which the owner ruled out on 2026-12-04 unless messages are encrypted on the machines before upload (design work).
2. Who pays, if dhnt provides it: a running cost that grows with users; a budget decision.
3. How a member gets access with no provider account: a scoped, expiring grant issued by the owner's outpost. A grant is a secret; how it reaches the member without the hub carrying it needs a design and an independent read.
Also: checking for new messages should not need a list call per machine per minute at scale (a contentless notice, or a longer interval).

Not started. Design note first; reuse the Sprint 789 store interface and gate; no second room layout.

## Owner, 2026-12-05: the backing store is per circle

Kept simple: one store per circle, as today. The owner considered a store per room and decided against it the same day. A circle picks one of the store kinds (GitHub, Drive, S3-compatible); every member of the circle must be able to reach that kind. The own-outposts store from todo 102e70fe stays as it is. No per-room setting, no list of stores on the card.

Switching a circle's store is kept simple too (owner, same day): the circle's card points at the new store and new messages go there. No migration of messages is supported. What each outpost already took in stays in its local transcript; the old store is left as it is for its owner to keep or delete. To state in the note and test: a message in flight at the switch is retried to the new store and shows once; an outpost that had not yet read the old store's last messages when the switch happened does not get them (say so in the command's output at the switch, with the fix: read before switching); a member who joins later sees only what the current store holds.

Owner, 2026-12-05 (evening): for chat between the owner's own machines the owner prefers a Drive folder or S3-compatible storage over a GitHub repository, and deferred setting a GitHub owner store. The first same-owner live test therefore waits on one of these two stores. Recorded only; not started.

## Triage, 2026-12-05 night (owner's go on the revised plan)

Story 6 of the revised plan, moved back into Sprint 795. Owner's plan names two bucket owners: the owner's own S3-compatible service, or a dhnt-provided default on AWS S3. Open decision before code: a dhnt bucket holds message bodies, which the 2026-12-04 rule ruled out unless encrypted on the machines before upload. Reuses story 5's rclone room store.

## Owner decision, 2026-12-05 night: bucket layout and encryption

- The dhnt default: ONE bucket, a prefix per circle (`circles/<circle-id>/rooms/<room>/<message-id>`), encryption on the machines before upload always on (dhnt stores only ciphertext, the hub never reads a body), members get short-lived credentials scoped to their circle's prefix. No bucket per circle (bucket quotas and global names; creating a bucket is an admin action).
- The owner's own S3-compatible service: the same, and only this: one bucket the owner names once, a folder per circle, the same room layout. No bucket per circle (owner, KISS). Encryption on by default; turning it off is an explicit per-circle choice.
- Background (AWS docs, checked 2026-12-05): S3 bills storage, requests and transfer out, not buckets; default quota 10,000 general purpose buckets per account (raised from 100 in Nov 2024); a fee above 2,000 buckets is reported in a translated announcement and is unverified in English.

## Owner decision, 2026-12-05 night: two store kinds

Store kinds are two, consistent with each other: git (any Git remote: GitHub, GitLab, self-hosted, a repository on the owner's own outpost) and drive (an rclone remote with a provider preset: Google Drive, OneDrive, Dropbox, the owner's own S3-compatible service, WebDAV). For a user's own service: one repository or one folder PER CIRCLE, no encryption. Only the dhnt default store (dhnt's S3) uses one bucket with a folder per circle and encryption on the machines before upload, always on. This story now builds the dhnt default store only (one bucket, a folder per circle, always encrypted, short-lived credentials scoped to the circle's folder). The owner's own S3-compatible service is a drive preset (story 9e31b467), one folder per circle, not encrypted. Supersedes the owner-bucket lines above.

## Owner decision, 2026-12-05 late night: GitHub store, managed buffer; Drive and S3 deferred

Deferred and unlinked from Sprint 795 by the owner. The layout and encryption decisions above stand for when it is picked up again.
