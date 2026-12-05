---
id: f82f7941b201
kind: enhancement
title: 'Site visitor questions: rate-limit anonymous callers by a server-observed client key'
seq: 3698
status: todo
priority: p2
labels:
    - site
created: 2026-12-05T14:46:54.914816Z
---

From the Sprint 794 R8 independent read (2026-12-05). (1) Availability: anonymous site_request callers have no pseudonym, so they share one per-visitor key; one anonymous caller can use the 3-per-10-minutes allowance for every anonymous visitor, and about 10 signed-in accounts can exhaust the overall 30. Needs a server-observed client key the site layer does not carry today. Notes: the admin lookup runs before the limiter (disk I/O on refused calls); the limiter is per process and resets on restart; JSON escaping can push a valid 512-byte question past the 1024-byte body and the refusal names the wrong limit; cross-host redaction could in theory lengthen a body past the receiver's check. Two further notes follow the same trust model as contact chat and belong with the private identity question: a circle member with store write access can forge the serving profile and create extra visitor rooms on the admin's host; a profile ID shaped like a local agent name would list the question in that agent's inbox as data.
