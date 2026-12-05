---
id: 6457c3532e80
kind: feature
title: 'S1: S3-compatible storage as the third store choice for chat and meet, for members with neither a GitHub nor a Google account'
seq: 3726
status: todo
priority: p1
labels:
    - chat
    - meet
    - storage
created: 2026-12-05T20:49:06.918745Z
sprint: 795
sprint_id: 5e960a5b-3a65-51be-be6f-12329464a109
sprint_title: Shape button to the director, shown on Riverside Bikes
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

## Owner, 2026-12-05: the backing store is a setting of each room

The store is chosen per room, not fixed per circle. Design points to settle in the note, smallest first:
- A circle (and the owner's own outposts) has a default store; a room may name another when it is opened. The choice is part of the room's own record and does not change afterwards, so a conversation never splits across stores.
- A member's outpost must be able to find a room without being told out of band: the circle card lists the stores the circle uses, default first, and intake reads each of them. A room in a store the card does not list is not found, which is the refusal case to test.
- Access follows the store kind: a GitHub store asks every member of that room for a GitHub account, a Drive store for a Google account, an S3-compatible store for neither. Opening a room in a store that some invited seat cannot reach fails with the cause and the fix (pick another store, or name what the member lacks).
- The own-outposts store from todo 102e70fe is the same idea: a room on the owner's own store. One mechanism, not two.
Check at source how much of this the Sprint 789 store interface already carries (the store address is per circle today), and what the room record already stores.
