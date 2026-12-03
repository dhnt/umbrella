---
id: 75dd5360a295
kind: bug
title: 'Inbox session sync sends the master account token to the attached satellite: 401 ''token signature is invalid''; cross-host mail never delivered'
seq: 3525
status: done
priority: p1
labels:
    - inbox
created: 2026-12-03T23:21:19.547007Z
closed: 2026-12-03T23:28:14.299439Z
---

Symptom: on a satellite-attached host, every `bashy inbox` prints "session: not synced — cloudbox request failed: 401 Unauthorized: invalid token: token signature is invalid (local mail unaffected)". Cross-host mail is never delivered into the reader's board. Seen all day 2026-12-03 and earlier: pre-existing, not a release-train regression.

Root cause (verified 2026-12-03 by the Sprint 779 conductor):
- `bashy inbox` delivery calls weave.DeliverRemoteMail -> EnsureRepoSession -> sessionCredentials -> resolveSessionCredentials, which calls `fleet.ResolveCloud(urlOverride, CLOUDBOX_TOKEN)` (yoke pkg/weave/session_repo.go:223).
- ResolveCloud picks its base from `CoordinationBase()` (yoke pkg/fleet/cloudbox.go:69), which is the FIRST ATTACHED SATELLITE's endpoint when the host has attachments.
- The token is the master-issued account token (CLOUDBOX_TOKEN, secrets.map binding @cloudbox-session-<host>). A satellite can't verify a master-signed token.
- Evidence: the same token gets 403 on the master (signature valid, scope insufficient) and 401 "token signature is invalid" on the attached satellite (/api/v1/members and /api/v1/tasks).
- The same class of bug was fixed today for `bashy offer ledger` (yoke 401451f5): CoordinationBase is a satellite; master-only routes need PortalBase.

Fix (small; pick one, record why):
(a) If repo sessions (the /api/v1/tasks session routes) live on the master, resolve the base with `fleet.ResolveMaster` (PortalBase) in resolveSessionCredentials.
(b) If sessions are meant to be coordinated on the attached satellite, exchange the account token for a satellite token first, as `bashy remote` does (fleet.SatelliteTokenSource, yoke pkg/offer/cmd.go remoteEndpoint).
Either way, the base and the token must come from the same authority. Add a unit test with a satellite attachment in agent.json that asserts the base and token pair (or the exchange).

Accept: on a satellite-attached host, `bashy inbox` shows no "not synced" warning, and mail posted on another host for this reader is delivered (a two-host test with cloudboxfake plus a fake satellite). Agent-first ("bashy is for agents"): silent cross-host mail loss means agents miss their messages.

Delivered (2026-12-03, Sprint 779 conductor, owner: "fix it now"): yoke main 8ec2ca68 implements option (a). Session sync resolves the master (fleet.ResolveMaster / PortalBase) instead of CoordinationBase; an explicit pointer base still wins. Option (b) was rejected: the satellite token exchange mints only host:proxy tokens, which the session routes refuse. Using the master for every host also keeps attached and unattached hosts on one session server. Evidence: the regression test TestSessionBaseIsTheMasterOnASatelliteAttachedHost fails on the old code (base = satellite) and passes; go test ./pkg/weave ok (251 s); vet clean. Live: the same token returns 401 on the satellite and 200 on master /api/v1/tasks. Ships to hosts with the next bashy yoke pin bump and release; the warning disappears after `bashy update` to that release. Possibly the same class of bug, not yet checked: yoke pkg/feed and pkg/chat also call fleet.ResolveCloud with an account token.
