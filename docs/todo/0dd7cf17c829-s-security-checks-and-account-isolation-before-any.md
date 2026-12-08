---
id: 0dd7cf17c829
kind: test
title: 'S: security checks and account isolation before any public listing'
seq: 3860
status: todo
priority: p0
labels:
    - security
created: 2026-12-08T21:27:35.275882Z
sprint: 819
sprint_id: bd1058d3-135f-5388-95c4-edbcb2394de8
sprint_title: Bashy CLI and MCP discovery across agent clients
---

Sprint 819 item S; plan docs/sprint-819-master-execution-plan.md. Owner, 2026-12-08: before advertising or listing, guarantee that one account's outposts, satellites, hosts, pages, secrets and emails never appear to another account unless the owner shared them. Outposts of one account have shown up under another owner's email in the past; this must be impossible, and code must make it so.
1. Root cause first: find every past crossover report, name the cause of each and record it here.
2. Structural guarantee: every read and every notification about an outpost or host goes through one owner-scoped path, so a lookup without the caller's account cannot be written. A test fails the build when a path returns such a record without that scope.
3. Proof on fakes: several fake accounts, each with its own outposts and one satellite; every surface an agent or person can reach (lists, directories, emails and notifications, pairing, the public wire protocol, CLI and MCP) is checked for zero crossover, including after re-pair, rename, sign-in with a second provider, and an account that reuses another's email alias.
4. Pre-listing security review of the public front door: sign-up and sign-in, pairing, token scope and expiry, what an unauthenticated caller can read, installer checksums.
Closes on the recorded causes, the guarantee merged with its test, and the fakes run green. Hosted changes ride the release train; internals of the hosted hub are not quoted in this public repository. Item C may not request the owner's go while this story is open.
