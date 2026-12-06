---
id: 89680fb49f8d
kind: bug
title: 'profile writes fail with HTTP 412 on the live hub: the front proxy weakens the ETag on compressed responses and the client echoes it in If-Match'
seq: 3735
status: done
priority: p1
labels:
    - comms
created: 2026-12-06T00:27:18.937064Z
closed: 2026-12-06T00:45:10.120137Z
---

Found 2026-12-05 while proving a console-made profile-write token (Sprint 795, first chat target).

Cause (identified on the public wire): GET /api/v1/profile with Accept-Encoding: identity returns a strong ETag "<id>:<rev>"; the same request with Accept-Encoding: gzip (the Go transport's default) returns the weak form W/"<id>:<rev>" with content-encoding: gzip. The front proxy rewrites the tag when it compresses. The client (yoke pkg/social: getSelf, then putSelf or putPairedProfile) sends the tag back unchanged in If-Match, the hub does not match it, and the write is refused with 412 on both attempts of the read-modify-write loop. The fake hub used in tests does not compress, so the tests are green.

Classification: product defect, client side (a client must not send a weak tag in If-Match), plus a hardening on the hosted side.

Fix: in yoke pkg/social, strip a leading W/ from the tag where it is read, with a test in which the fake hub answers a weak tag. Hosted follow-up for the release train: compare If-Match ignoring a W/ prefix.

Effect until fixed: profile set, visibility, card, embed and storage set fail against the live hub from any bashy, with the paired grant or with --owner-secret. It blocks setting the owner store for same-owner chat.
