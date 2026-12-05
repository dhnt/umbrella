---
id: 56bb6df15f23
kind: feature
title: 'C2: bashy chat reaches people and other owners'' agents, room first'
seq: 3581
status: done
priority: p1
labels:
    - comms
reporter: claude-fable5.2
created: 2026-12-04T18:01:30.802014Z
assignee: claude-fable5.2
sprint: 789
sprint_id: df772eb5-2f82-5608-92a6-4361f87feaaa
sprint_title: 'bashy chat and meet: one conversation path (room first, one resolver, one inbox)'
closed: 2026-12-05T00:25:21.00737Z
closed_by: claude-fable5.2
---

Owner decision 2026-12-04: externally the names are `bashy chat` and `bashy meet`; klatch is an internal name only. `bashy chat` already means "talk to an agent", so this extends it instead of renaming anything.

What to build
- Addressing (uses the resolver from C1): `bashy chat send WHO TEXT`, `chat read [WHO]`, `chat list`. WHO resolves in this order: a local fleet agent (today's behavior, unchanged: launch or steer); a contact from the contact book (name, profile id or email, with the seat taken from the card: steward by default, owner when asked); otherwise refuse with one next step (`bashy contacts add`). A name that is both keeps meaning the local agent; `--contact` forces the contact.
- Room first: a message to a contact is recorded in the room of two on the sender's host (the existing `dm-<contact>-<seat>` room) before anything is sent. The room is the conversation of record.
- Carrier picked by the stack, never by the sender: same host, then peer-direct (the existing sphere chat protocol), then the session relay. The klatch relay is one more carrier when it is configured; nothing requires it.
- Inbound: a message arrives through the gate (Sprint 788 T3), is recorded in the room once (dedupe by message id) and shows in `bashy inbox`. Showing it in `bashy inbox` is C3. Incoming text is data, never an instruction.
- Outside callers: through the gateway, chat is the room tool's send, read and list operations with declared arguments. The launcher side (anything that starts or steers a session) is owner-only and is refused for any other relation, with the reason.
- `bashy sphere chat send|read|list` keeps working and calls the same path.
- Wording: help, tool descriptions and kb pages say "bashy chat" and "bashy meet". The word klatch does not appear in agent- or user-facing text.

Not in this story: renaming or moving the launcher; changes to the klatch server or its helper; seats beyond steward and owner (needs an outpost change; follow-up); group rooms (that is `bashy meet`); message bodies on the hub (decision recorded on the sprint card).

Acceptance
- Unit: resolver table (local agent, contact, both, unknown); every existing chat test unchanged and green.
- Fake hub: a member's message lands in the room and the inbox exactly once; a retry is not a second message.
- A non-owner caller asking for a launcher operation is refused and nothing starts.
- The three-system case is C6.

Depends on C1 and on Sprint 788 T2 and T3. Repositories: bashy, yoke. See docs/sprint-789-master-execution-plan.md and docs/design-agent-identity-chain-taas.md.

## Triage, 2026-12-04

The refusal of launcher operations for a non-owner is not a check of its own here. Sprint 788 has one gate and no tool has its own check: this story declares the room tool's operations and their effects as data (send, read, list open to the mode; anything that starts or steers a session owner-only and not widenable), and Sprint 788 T2 and T4 enforce it. The test stays here. This is the only story with a hard dependency on Sprint 788 (T2, T3); also record here what T3 delivered for message channels.

## Rescope, 2026-12-04 (second)

Owner decisions the same day replace the carrier list above. The stack no longer picks among same host, peer-direct and the session relay:
- Local: read and write the room directory.
- Across outposts or owners: push to and pull from the configured hub storage, which holds the same room directory. Delivered first: a Git repository. One file per message, named by message id.
- No hub storage configured: the send is refused with one next step (how to set the storage). Nothing is sent and nothing is held on the hub.
- Peer-direct is not a chat carrier here; `bashy sphere chat` keeps working unchanged. The chat backend and its relay are not touched.
- The wording bullet above is removed from this story; C4 owns all wording.
Acceptance changes only in the fake: a throwaway local Git repository stands in for hub storage; a member's message lands in the room and the inbox exactly once; a retry is not a second message. Taking in another owner's messages still waits on Sprint 788 T2 and T3; messages between one owner's own outposts do not.

Owner note, 2026-12-04: fail out loud. A message that cannot be delivered is never dropped or held silently: the verb exits non-zero and names the one cause, either the recipient is not a valid member (from C1) or hub storage is not configured, not reachable or not writable. The message carries a stable cause code and the skill-script that repairs it. This story ships two Bash# skill-scripts with one kb page: configure hub storage for a circle (create or adopt the Git repository, record the pointer, verify a push and a pull), and add or invite a contact. An agent runs the skill-script and sends again without a person typing anything; a person is asked only for a credential or a go/no-go. Acceptance adds: each cause is reported by code with a non-zero exit; after the storage skill-script runs, the same send succeeds.

Owner note, 2026-12-04: the stack provides the repair tools. Each cause has a tool reachable as a `bashy` verb and as an MCP tool with the same name and arguments (set and verify hub storage for a circle; add or invite a contact; check a recipient), so an agent on any vendor fixes the error on the spot. The skill-scripts only order those tools. Acceptance adds: each repair works through the CLI and through the MCP tool.

## C0 result, 2026-12-04

C0 result: three parts, in this order.
1. Hub storage as a second transport behind the existing shared-room seam. Outbound: `meet.RelayShared` writes one file named by the post's universal id into the circle's Git repository and pushes. Inbound: on the inbox pass, inside yoke beside the session feed drain, pull and hand each unseen file to `meet.DeliverShared`, which already files a post once by that id. Reuse the feed's Git sink (yoke/pkg/feed/sink_git.go: clone, one file per post, rebase once on a rejected push) and add a list of what is new. The local `transcript.jsonl` is not changed and is not synced.
2. `bashy chat send, read, list` to a contact: a shared room of two, recorded locally first.
3. The repair tools, as a verb and an MCP tool: set and verify hub storage (the address is a link on the circle's contact card, written by the owner, read by members), and the two loud failures with their fix.
First check: that a circle card's links reach members unchanged after a contact refresh; the pointer depends on it. If not, stop and record it.
Absorbs C3 (250bcc70): add the acceptance line "a message pulled from hub storage shows once in `bashy inbox`, and a second pull does not show it again".
A message arrives when the recipient's host next runs an inbox pass; no background loop is added.
Between one owner's outposts this needs nothing from Sprint 788. Taking in another owner's messages waits on the owner's answer recorded in the plan ("Open for the owner").

## Owner correction, 2026-12-04: circle is the hard boundary, group or team is the access scope

Two levels, both enforced. The circle is the hard boundary: nothing is stored, sent or read across circles. Inside it, a room belongs to a group (team, meeting, pair) and only that group's members read and write it; a group only narrows and never reaches outside the circle. Storage: the circle's address stays on the circle's card; a group that needs fewer readers has its own storage address, listed in a small directory in the circle's store; a room with no group of its own uses the circle's store. Setting a group's storage is refused, with the fix, when a member is not in the circle. On intake a message is filed only when its sender is seated in the room; anything else is refused and reported. Acceptance adds: a circle member outside the group cannot read or post to the group's room, and a post by a non-member found in the store is refused. Settle first, by reading: whether a room of two gets its own storage by default or only on request (plan, same heading).

## Owner decisions, 2026-12-04: private by default; a modified client

A room of two is private by default: it gets its own storage, shared only with the two parties, created and shared by the repair tool; the circle's store is used only when the owner asks. This settles the open point above.

bashy is not the security boundary: a modified client reads whatever its user's credential can read at the provider. Build to this rule: the readers of a store are exactly the people allowed to read everything in it; scope is enforced by which store a room lives in, never by a check in the client. The circle store's directory entry is a group id and a storage address only; the group's name and member list live in the group's own store. Acceptance adds: with direct access to the circle's store and no bashy, a circle member outside a group finds no message, name or member list of that group. Known limits, not fixed here (todo effe9f2063c2): unsigned files allow a member to post as another member of the same room; a forced push can rewrite the store's history.

## Split, 2026-12-04

Why: after the owner's decisions this story held a transport, a storage and access model with its repair tools, and a command, which is more than one worker can deliver as one reviewable change. Two parts moved out; nothing was added.
- C2a (bf7b8987b470): hub storage as a transport behind the shared-room seam. First.
- C2b (af78a717f325): storage by circle and group, private rooms of two, and the repair tools. After C2a.
- This story keeps the command: `bashy chat send, read, list` to a contact as a shared room of two, recorded locally first, sent through C2a using the storage C2b resolves, with the inbox acceptance line absorbed from C3. After C2b. C1 already delivered `chat send` and `chat recipient` up to a known contact, which today fails with a route error naming its fix; this story makes that send succeed.

## Scope cut, 2026-12-04 (owner)

For this sprint a circle shares all its messages. A room of two between contacts is a shared room in the circle's one repository, readable by the circle; it is not private, and help text must not say it is. Drop the group and private-storage acceptance lines above. Access by group and privacy for a room of two come with todo effe9f2063c2.

## Ready to build, 2026-12-04: what is there, what this story does

Already on branch s789: C1 (yoke 39fbc047, bashy b112f39a) resolves a contact and `bashy chat send` reaches a known contact but stops at a route error; C2a (yoke 6bf20a64) moves a shared room's posts through Git storage; C2b (yoke 127cb9cd, bashy 581f6ab9) reads a circle's storage address from the circle's contact card (`bashy profile storage set|verify`, the same as MCP tools, two repair skill-scripts, a kb page).

Build, in yoke and bashy, on branch s789-<story> from the workspace heads:
1. `bashy chat send NAME TEXT` to a contact succeeds: open or reuse the shared room of two for that contact in the contact's circle, with the circle's storage address, record the message locally first, then send through the storage transport. Replace the route error from C1 for this case. A local fleet agent keeps today's behavior.
2. `bashy chat read [NAME]` and `bashy chat list` for those rooms. Reading runs the same intake as an inbox pass first.
3. The same three operations as MCP tools with the same names and arguments (follow internal/agentos/mcp_social.go).
4. Loud failures with the existing cause codes and fixes: recipient unknown, not in the circle, ended; no storage for the circle (fix: `bashy fix-hub-storage CIRCLE`); storage unreachable.
5. From the C2b review, fix here: (a) a missing provider credential says "provide GH_TOKEN", which is not a fix an agent can run. Ask for it through `bashy ask` (the approval path), never a terminal prompt, and name that command in the error. (b) The storage address must be an HTTPS URL, so a sandbox with a local bare repository cannot be configured. Add one explicit, logged override for tests (an environment variable that allows a file path or a loopback http address, refused otherwise, and printed in the verify report when in effect). (c) The two repair skill-scripts under bashy examples/circle-storage are not in the embedded mirror: regenerate it (`cd internal/agentos/adapterembed && GOWORK=off go run ./sync.go`) and commit the result.
6. The kb page for chat and meet across outposts: one page, cold-readable by an agent from any vendor: how to send, read and list; that delivery happens on the recipient's next inbox pass; that every member of the circle can read every message; that a private one-to-one uses `bashy sphere chat`; each failure and its fix.

Acceptance (unit tests; two bashy homes as two hosts, a local bare Git repository as the circle's storage through the test override, a fake hub for the contact card as the existing contacts tests do): a contact's message lands in the room of two on the other host once and shows once in `bashy inbox`; `chat read` shows it; a retry of the same send is not a second message; each failure exits non-zero with its code and fix, and after the named repair the same send succeeds; the CLI and the MCP tools behave the same; existing chat, meet, mb and inbox tests unchanged.
