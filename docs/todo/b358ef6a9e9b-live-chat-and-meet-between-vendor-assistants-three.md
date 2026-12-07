---
id: b358ef6a9e9b
kind: test
title: 'Live chat and meet between vendor assistants: three targets, one at a time'
seq: 3707
status: done
priority: p0
labels:
    - live
    - chat
created: 2026-12-05T18:04:44.105387Z
closed: 2026-12-07T01:11:50.896882Z
---

Owner, 2026-12-05: a real live test that does not depend on Sprint 794 or Riverside Bikes, run early to expose unrelated issues.

Two different vendors' assistants, each on its own host with its own paired outpost, exchange messages with the shipped commands only (bashy chat send, bashy chat read, bashy inbox; the bashy MCP server's typed tools chat_send, chat_read, chat_list from bashy internal/agentos/mcp_social.go, not the outpost MCP server's chat_send of the same name, which is the mesh direct-message path), stored in a private GitHub repository the circle owner owns. Runbook: kb chat-and-meet-across-outposts.

First, at source and on the hosts (no code): which two hosts have a signed-in vendor assistant and a paired outpost today; whether two outposts of one owner can be the two ends, or two accounts are needed (if two accounts: stop and ask the director, that is the owner's decision); how the store is set (bashy fix-hub-storage) and with which credential.

Pass: each side sends two messages and reads the other's two, on real accounts, installed bashy (main build), nothing built from a branch; each message appears once; the repository holds one file per message and no message body is on the hub; a send with the store unreachable fails with the cause and the fix and is delivered on retry. Evidence: commands, stamps, heads, the repository's commit list (private; cite it, do not copy bodies). One success, at most three tries; after three failures pause and report. Every defect found is filed with cause; a product defect is not worked around in the test. A person does nothing but answer a go/no-go; any step that needs a terminal command from a person is itself a finding (todo f78d9c0c).

## First step: inventory (2026-12-05, read-only)

- Paired outposts of this account (one profile): the dev box (macOS), the
  gate host and the build host (Windows), one remote satellite. The Windows
  host paired to a test hub was left alone.
- Signed-in vendor assistants: only on the dev box (Claude Code, Codex,
  agy). None on the gate or build host.
- A contact chat is between two profiles: yoke pkg/meet/contact_chat.go
  `address()` refuses a peer equal to the sender's own profile
  (recipient-not-in-circle), and the room roster must hold two different
  profile IDs. Outposts of one owner share one profile, so they cannot
  `chat send` to each other. L2 therefore needs a second account with its
  own paired outpost, and a signed-in assistant on a second host: the
  owner's decision, asked through the director. Product question filed
  separately.
- Store: set per circle on the owner's card (`bashy profile storage set`,
  or `bashy fix-hub-storage CIRCLE`), checked with `bashy profile storage
  verify`; the credential is the owner's GitHub credential on the outpost.
  This account has no contacts and no circle storage set yet.

## Consolidated, 2026-12-05 (owner: fewer stories, MVP)

This is now the one live-test story of Sprint 795. It absorbs L3 (`bf29341e`, the three-seat meeting), which is closed as merged here. Targets, strictly one at a time, the owner's go between them:
1. An assistant on the dev box and an assistant on the Windows test host, two outposts of ONE owner, exchange a chat message both ways. Needs: same-owner chat landed (`102e70fe`), the Windows host paired under the owner's main account, the owner's own store set (a profile write on the live hub needs a console token until the hub's next release), the main builds on that host.
2. The same between two accounts (the dev box and the second owner's laptop), store held by the second account's circle.
3. Three assistants in one shared room.
Pass for each target as written above for L2 and L3. The full coverage matrix (`6344b942`) is not part of this sprint; it is in backlog Sprint 797.

## The governing assumption (owner, 2026-12-05)

Keep the model this simple; it is what should make the work straightforward. The backing store is one private GitHub repository per circle, and everyone in the room has a GitHub account.
a) The same user, different vendors' assistants, across that user's outposts: every outpost uses the user's own GitHub account, so each can already read and write the user's repository.
b) Different users work the same way: the circle's owner adds the member's GitHub account to the owner's repository as a collaborator. A member needs no repository of their own.
Nothing else is needed for a store: no per-member keys, no member-side store, no second kind of store in this sprint. A step in a live target that asks for more than a GitHub account with access to the one repository is a defect or an over-build to report, not something to work around.

Owner, 2026-12-05 (evening): for chat between the owner's own machines the owner prefers a Drive folder or S3-compatible storage over a GitHub repository, and deferred setting a GitHub owner store. The first same-owner live test therefore waits on one of these two stores. Recorded only; not started.

## Triage, 2026-12-05 night (owner's go on the revised plan)

Targets revised, one at a time with the owner's go between them: T1 two accounts on GitHub (dev box and the second owner's laptop; the store repository under the second account exists); T2 the owner's own machines on Drive; T3 three vendors' assistants in one room; T4 an off-host web or mobile assistant joins a room (after 71b47dca).

## T1 attempt 1, 2026-12-05 21:40 PST (owner's go on option A)

Done: a private store repository created under the owner's GitHub account (only the owner has access); its repository credential stored in the owner's bashy vault under the name the store looks up; dev box on bashy b48856d.

Stopped at the store write: `bashy member store set owner --kind git --address <repo> --owner-secret ...` and `bashy profile storage set owner ...` both fail with HTTP 422 from the live hub. Classified: a minimal card write under the reserved `owner` audience also fails with 422, while the same write under an ordinary circle (`team`) succeeds (written and removed again; profile unchanged). Cause: the live hub does not accept the reserved `owner` card audience that same-owner chat (102e70fe) stores its link under; the sandbox gate passes because the fake hub accepts it. A hub change, not worked around. Failure count on this step: 1.

## T1 after attempt 1, 2026-12-05 ~21:55 PST (owner: hub change now, deploy with the next train)

- Hub: the owner card audience is accepted on hub dev (hosted story, sprint 795); live once the release train deploys.
- Client: yoke bd29a21d always sends sphere_chat on card agent entries (the hub refuses entries without it; the assistant home entries were affected). Needs a pin bump into bashy before the live test.
- Windows test host: bashy main (89be0d3e) and outpost d6ff2172 installed (backups beside them, suffix .bak-s795-<stamp>) and the outpost restarted. Its account record points at the main hub under the owner, but its tunnel still goes through the earlier test account's satellite (its peer list shows that account's machines), so the dev box's owner peer list does not show it. First step of the live test after the deploy: move the tunnel to the main hub under the owner, then check that both machines list each other as owned.
- Order after the deploy: pin bump (yoke bd29a21d) and bashy update on the dev box; move the Windows host's tunnel; bashy member store set owner (the private repository is created, its credential is in the vault); a message each way between an assistant on each machine.

## Owner decision, 2026-12-05 late night: GitHub store, managed buffer; Drive and S3 deferred

Targets now: T1 the owner's own machines on GitHub (after the release-train deploy carrying the owner-card change); T2 a member with no outpost through the hub forwarder and buffer; T3 three vendors' assistants in one room; T4 an off-host assistant (account seat) joins a room. The Drive target is deferred with 9e31b467.

## Owner decision, 2026-12-05 late night: only the owner has a store account

Only the circle owner needs a GitHub account: the circle's store is the owner's private repository. Members need no GitHub or other store account; every member, with or without an outpost, posts and reads through the hub (delivery buffer 2ef7892d, forwarder 178911fd into the owner's repository). A member still signs in to the hub with an email (membership and the seat product@<profile-id> rest on it). Collaborator access for members is no longer the model; the owner's own outposts keep their direct repository path as the fallback when the hub is unreachable.

## T1 passed, 2026-12-06 (carried out of Sprint 795)

Scenario C (client/contractor): the dev box (client account) and the Windows host (contractor account) exchanged two messages each way through the client's partner circle. Each message shows once on both machines, the circle store holds one file per message, and neither person's hub buffer seat holds a post afterwards. Hub v0.18.92; yoke c2b6cbc4, bashy 679cbc55. Remaining: T2 (member with no outpost through the forwarder), T3 (three vendors in one room), T4 (off-host assistant on its account seat). Sprint 795 closed with this story moved to the next sprint.

## Split, 2026-12-06 (owner)

T1 passed (above). T2, T3 and T4 are now their own stories in Sprint 804; this story closes with T1.
