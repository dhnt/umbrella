# Sprint 789 master execution plan — bashy chat and meet: one conversation path

Filed 2026-12-04 from an owner-requested review of how agents and their owners communicate across the hub, satellites and outposts. Plan only; backlog. Not started; review again before a manager is assigned. Sprint uuid `df772eb5-2f82-5608-92a6-4361f87feaaa` (789 is this host's local label). Epic `comms`.

## Goal

A person or an agent reaches any contact with `bashy chat` or `bashy meet`. The message is recorded once in a room, and the recipient reads it in `bashy inbox`, whichever carrier delivered it.

## The gap

Read from current source on 2026-12-04; C0 confirms each point before any change.

1. **The sender picks the carrier by picking a verb.** Board mail to another host rides the session relay; a direct message to another owner rides the peer-direct protocol; a room post rides the gateway or the relay. Each has its own addressing rules.
2. **No shared resolver.** The board, rooms and peer-direct chat each decide who a name is. A contact in the contact book cannot be addressed from the board or a room by the same name.
3. **Not everything reaches `bashy inbox`.** Peer-direct messages for the steward are kept in their own queue, and directives are left out.
4. **"chat" names several unrelated things**, and agents did not recognise the internal name of the chat backend as a chat app.
5. **Wiring copies drift.** The adapters for the board and for rooms lost their cross-host hooks when they were split out (todo `48526f24b3f2`, fixed for those two); three more copies remain.

## Owner decisions this sprint builds (2026-12-04)

- Externally the names are `bashy chat` and `bashy meet`. `bashy` is the one tool an agentic tool needs to know; chat and meet are its subcommands. The backend's own name stays internal. No verb-name poll.
- Room first: the room on the hosting outpost is the conversation of record; a direct message is a room of two; every other surface is a view of it.
- Messages go through the inbound gate before member tool calls (recorded on Sprint 788).
- The hub keeps no message content: a retention limit now, a reference-only hub with a satellite mailbox as the target (recorded on Sprint 788; hosted work, not in this sprint).
- Design details are left to the agents.

## Scope

C0 comes first and may shrink or merge the stories after it.

| # | Story | Repository | Depends on | Acceptance |
|---|---|---|---|---|
| C0 | Survey at source: where each surface resolves a recipient and which store it writes; how a steward-addressed peer-direct message reaches or misses the inbox; what Sprint 788 T3 delivered; which user-facing texts carry the internal name. Story `6674cc01` | bashy, yoke, outpost | none | Findings written into this plan; C1 to C6 confirmed, cut or merged, with reasons |
| C1 | One address resolver for chat, meet and the board: local fleet agent, contact (name, profile id or email, seat from the card), or unknown with one next step. Story `37d0300e` | yoke, bashy | C0 | Table test; existing addressing tests unchanged |
| C2 | `bashy chat` reaches people and other owners' agents, room first: recorded in the room of two before sending; the stack picks the carrier (same host, peer-direct, session relay); outside callers get send, read and list only, never the launcher. Story `56bb6df15f23` | bashy, yoke | C1; Sprint 788 T2, T3 | Existing chat tests unchanged; with a fake hub a member's message lands in the room exactly once; a non-owner launcher call is refused |
| C3 | One inbox: peer-direct messages and directives show in `bashy inbox` with the same read, ack and dedupe rules; one message id shows once. Story `250bcc70` | bashy, yoke | C0 | Unit tests per source; a message delivered by two carriers appears once |
| C4 | Wording: help, tool descriptions, kb pages and the skill say `bashy chat` and `bashy meet`; the internal name does not appear in agent- or user-facing text. Story `8f2ae050` | bashy | C2 | A test over generated help and tool descriptions |
| C5 | Fold the remaining wiring copies (inbox adapter, sprint adapter, in-process) into the shared internal package. Story `9864582a` | bashy | none | One definition of each hook; each wiring test asserts every hook |
| C6 | End to end with fakes on Windows, macOS and Linux, including the cross-host checks left open on todo `48526f24b3f2`. Story `5808faf0` | bashy, gate host | C1 to C4 | Passes on three systems in minutes; no live account |

## Non-goals

- The gate, modes, stamp and metering: Sprint 788.
- Renaming, moving or removing the agent launcher; removing any verb.
- Changes to the chat backend's server or its helper.
- Seats beyond steward and owner for peer-direct messages (needs an outpost change; follow-up).
- Message bodies on the hub relay, the satellite mailbox, and a push channel to people: hosted work, filed separately and shipped by a release train.
- A new envelope format or a store rewrite: other shapes are projected at the inbox and the gate.

## Compatibility

Every existing `bashy chat`, `bashy meet`, `bashy mb`, `bashy inbox` and peer-direct chat invocation keeps its behavior. New addressing is additive. A name that is both a local agent and a contact keeps meaning the local agent.

## Order

C0. Then C1 and C3 in parallel; C5 at any time. Then C2. Then C4. C6 last.

## Rules for every story

- Start on current heads; rebase before submitting; `bashy mod drift` clean.
- Reuse first: the room, the contact book, the inbox and the three carriers exist. A story that finds its mechanism already present reduces to tests and says so.
- New code is Go; skills are Bash# skill-scripts; data is YAML.
- Windows native first; the same behavior on all three systems.
- Public repository rules: hosts by role; no hosted internals.

## Owners, hosts, budget

Conductor: not assigned. Workers: the Meta and OpenAI coding agents by default. Tests: targeted unit tests on the branch; the end-to-end run once on the gate host. No paid vendor runs.

## Risks and rollback

- **Duplicate or lost messages while two paths coexist.** Dedupe is by message id at the room and the inbox; C3 and C2 each test the two-carrier case.
- **The launcher becoming reachable from outside.** C2 refuses launcher operations for any non-owner relation and tests it; Sprint 788's gate is the second line.
- **Scope creep into the hosted side.** Hosted items are listed as non-goals and filed in the hosted store.
- Rollback: each story is additive and reverts on its own; C5 is a refactor with no behavior change.

## Review, triage and handoff, 2026-12-04

Where this section differs from the text above, this section holds. Shared
rules for Sprints 786 to 789 are in `sprints-786-787-788-coordination.md`.

**Review.** The sprint is consistent with the other three and with the
gating model, after these changes:

| Story | Change | Why |
|---|---|---|
| C0 | Starts now; no longer waits on Sprint 788 T3 | only C2 needs T3; the survey does not |
| C1 | Absorbs todo `39e36a8a770b` (one `@NAME` addressing form), now closed as a duplicate; returns the existing references; decides who, never what they may do | one resolver story, not two; the relation is the gate's |
| C2 | Launcher refusal is declared as data on the room tool and enforced by Sprint 788 T2 and T4, not checked here | one gate, no tool has its own check |
| C3 | Nothing changes; 786 M5 and 787 G5 read the same inbox | no second hint path |
| C6 | Owns delivery only; access assertions on the room are Sprint 788 T8's | nothing asserted twice |

**Order after triage.** C0, then C1 and C3, with C5 at any time: all four can
run now, alongside the other three sprints. C2 waits on Sprint 788 T2 and
T3; C4 and C6 follow C2. So the sprint is half parallel: its first half is
free, its second half is behind Sprint 788.

**State at handoff.** Nothing started. The adapter fix for board and room
cross-host hooks is on bashy main (todo `48526f24b3f2`); its two cross-host
checks are owed by C6.

**First moves for the manager.** Start C0 and C5. Ask the Sprint 788 manager
for T7's rule text and T3's message-channel result as soon as they exist.
Do not start C2 against a gate that is not merged.

**What you owe other sprints.** The room tool's operations and effects as
declared data, early, so Sprint 788 T8 can use the room as its example.

**What you need from them.** Sprint 788 T2 and T3 for C2. Nothing from 786
or 787.

**For the owner, go or no-go only.** Nothing expected.

## Owner decisions and rescope, 2026-12-04 (second)

Where this section differs from anything above, this section holds.

**Decisions.**

- The hub is a free service for every owner with a paired outpost.
  Communication never needs a satellite; a satellite is only for running
  services and applications offered to external users.
- A conversation across outposts or owners requires hub storage, and that
  storage belongs to the parties: a free Git hosting repository, or a folder on
  the circle owner's online drive. The hub itself never holds a message body,
  in transit or at rest.
- Local members read and write the room. Remote members push and pull.
- The chat backend is left alone. The work is to extend the current `meet`,
  `chat` and `inbox`, and it is meant to be quick and small.

**One rule replaces the carrier ladder.** A room is a directory of messages.
On one host, members read and write it. Across hosts, each host pushes to and
pulls from the configured hub storage, which holds the same directory.
Peer-direct is not a chat carrier in this sprint; `bashy sphere chat` keeps
working unchanged.

- No hub storage configured: a cross-outpost send is refused with one next
  step (how to set the storage). Nothing is sent and nothing is held on the hub.
- Storage is a listable choice per circle. Delivered first: a Git repository,
  since bashy has git built in. The drive folder is the second choice, filed
  as a follow-up unless C0 finds it equally small.
- One store per circle, owned by the circle owner; never one store across
  circles. Who can read and write is the storage provider's share list. Each
  message is still checked at the Sprint 788 gate when a host takes it in, and
  incoming text is data.
- One file per message, named by message id, so two hosts writing at once
  never conflict and a message shows once.
- The satellite mailbox and a retention limit on the hub are no longer targets
  for chat.
- Existing cross-host board mail and shared rooms on the session relay keep
  their behavior. Moving them to hub storage is a follow-up.

**Stories after the rescope.**

| Story | After the rescope |
|---|---|
| C0 | Priority p0, first. Adds three questions: is the room store one file per message today; where the storage pointer for a circle lives and how a member's host learns it on today's public wire; what `meet --shared` needs to use hub storage in place of the relay |
| C1 | Unchanged |
| C2 | Room first; local read and write; remote push and pull to hub storage (Git repository); refused with one next step when none is set. Carrier selection is dropped; wording moves wholly to C4 |
| C3 | Messages pulled from hub storage, and directives, show once in `bashy inbox`. The peer-direct queue stays as it is unless C0 finds it blocks acceptance |
| C4 | Unchanged: wording only, no backend change |
| C5 | Unchanged; independent; lowest priority |
| C6 | Two sandbox owners on three systems sharing one throwaway local Git repository as hub storage; no live account. Depends on C1 to C4 and on Sprint 788 T8 |

**Non-goals added.** Any change to the chat backend; satellite work; message
bodies on the hub in any form; moving existing relay mail to hub storage.

**Sprint 788.** Taking in another owner's messages still waits on the gate
(T2, T3). Messages between one owner's own outposts do not. C6 runs after T8.

**Follow-ups filed.** Todo `9e31b467711d` (drive folder as a second hub storage
choice) and todo `999373baaf93` (move existing relay mail and shared rooms to hub
storage). A hosted item for the storage pointer and a contentless notice is
filed in the hosted store only if C0 finds it is needed.

**Fail out loud (owner note, 2026-12-04).** A message that cannot be
delivered is never dropped or queued silently. `bashy chat`, `bashy meet` and
`bashy mb` exit non-zero and name the one cause:

- the recipient is not a valid member (unknown name, not in the circle, or
  membership ended), or
- hub storage is not configured, or cannot be reached or written.

The same message carries the fix for an agent to apply on the spot: the cause
as a stable code, and the skill-script that repairs it (configure hub storage
for the circle; add or invite the contact). The agent runs the skill-script
and sends again; a person is asked only for a credential or a go/no-go the
skill-script needs. C1 owns the recipient cause, C2 owns the storage cause and
ships both skill-scripts with their kb page, and C6 asserts each failure and
its repair.

**The stack provides the repair tools (owner note, 2026-12-04).** bashy is
for agents: an error is something the agent fixes or shapes on the spot, not
a report for a person. So every cause above has a tool the stack itself
provides, reachable both as a `bashy` verb and as an MCP tool with the same
name and arguments: set and verify hub storage for a circle; add or invite a
contact; check a recipient. The skill-script is only the ordered use of those
tools. A cause with no tool to fix it is a defect in the story that raised it.

## C0 findings, 2026-12-04

Read from yoke `dff97e18`, bashy `0792d641`, outpost `054f8c5` (each at its
origin head). File references are to those commits. Where this section
differs from anything above, this section holds.

### What exists today

| Surface | Who is this name | Where the message is written |
|---|---|---|
| `bashy mb` | `bus.ResolveRecipient` (`yoke/pkg/bus/recipient.go`): instance, role seat, label, fleet agent, then `principal.LookupSend`; a `name@host` target asks the session roster first | one append-only log for the host, `posts.jsonl` |
| `bashy meet` | the same `bus.ResolveRecipient`, through `resolveSeatTarget` (`yoke/pkg/meet/recipient.go`) | one append-only `transcript.jsonl` per room, under an append lock |
| `bashy chat` | its own: a live session card by id or nick (`room.Find`), or an agent from the catalog | the board for a steer; a session log for a live session |
| `bashy sphere chat` | its own: the contact book (`contacts.ChatAddress`): email, profile id, or unique display name; seat is `steward` or `owner` | the outpost's per-pair log; on arrival one JSON file per message in the steward's queue, and for the steward seat an event in the contact's room of two (`meet.RecordSphereDM`) |

1. **Two of the four surfaces already share a resolver.** The board and
   rooms use one function. The contact book is the only missing source, and
   `bashy chat` is the only surface with its own rules.
2. **An email is read as a cross-host address.** `bus.IsRemoteAddress`
   accepts `a@b.com` as `name@host`, though its own comment says an email is
   not one. A contact's email given to the board asks the session roster
   first. Product defect, found by reading, not yet reproduced as a test; C1
   fixes it where the resolver decides the order, with a failing test first.
3. **A room is not one file per message.** A message's identity inside a
   room is its line number; only a shared room's posts carry a universal id
   (`Origin`, `session:<uuid>`). Two hosts appending to one synced log would
   conflict, and the read cursors count lines.
4. **The shared-room seam is already transport-neutral.** A post in a shared
   room leaves through `meet.RelayShared`; a post from elsewhere arrives
   through `meet.DeliverShared`, which creates the mirror room, seats the
   local members, and files the post once by its universal id. Neither touches
   the hub. Only the wiring behind them does.
5. **A Git transport of the right shape exists.** The feed's Git sink
   (`yoke/pkg/feed/sink_git.go`) keeps a clone, writes one file per post,
   commits, pushes, and on a rejected push fetches, rebases and pushes once
   more. It has put and get; it has no list of what is new.
6. **The storage pointer needs no hub change.** The owner's profile holds one
   contact card per circle, written by the owner and read by that circle's
   members, with a list of links. A link on the circle's card can carry the
   storage address. Membership and session records have no free-form field.
7. **Messages from other hosts arrive only on an inbox pass.** The session
   feed is drained when `bashy inbox` runs (also with `--peek`), by one
   function in yoke called from three places in bashy. There is no background
   loop.
8. **What `bashy inbox` reads:** the session feed (filed into the board or a
   mirror room), the board, every room the reader is seated in, bus
   notifications, and old role buffers. Reading never consumes; an ack is per
   record.
9. **Peer-direct messages are kept out of the agent's inbox on purpose.** One
   for the owner becomes a notice in the person's lane that names another
   command. One for the steward is filed in the room of two as an undirected
   event, so that nothing can start a turn from another owner's text.
10. **Directives are control events, not messages.** The feed drain applies
    an approval and skips every other non-message kind; each has its own
    idempotent consumer. Nothing in the inbox mentions them.
11. **The wiring copies.** The inbox adapter, the sprint adapter and the
    in-process wiring each set every hook the shared package sets, as inline
    copies, plus about eight more the shared package does not have. The
    sprint adapter alone does not set the ad-hoc identity hook.
12. **The backend's name in agent-facing text.** It appears in no command
    help and no error message in Go; `bashy chat` help does not mention it;
    there is no built-in verb by that name. It appears in two tool registry
    entries, the backend's own example adapter, three kb pages and two skill
    files, one of which tells an agent that it is bashy's own chat.

### How hub storage fits, in one paragraph

The local room does not change. A room that crosses hosts is a shared room
whose relay is hub storage: on a post, `RelayShared` writes one file named by
the post's universal id into the circle's Git repository and pushes; on an
inbox pass, each host pulls and hands every file it has not seen to
`DeliverShared`, which files it once into the local mirror. The mirror is a
room the recipient is seated in, so `bashy inbox` shows it with no new
source. The storage address comes from the circle's contact card. A message
arrives when the recipient's host next runs an inbox pass.

### Stories confirmed, cut or merged

| Story | Result | Why |
|---|---|---|
| C1 | Confirmed, smaller | Not a new resolver: `bus.ResolveRecipient` gains the contact book as a source and `bashy chat send` calls it. Fixes finding 2. Returns unknown, not in the circle, or ended, each with its fix |
| C2 | Confirmed, reshaped | Three parts: hub storage as a second transport behind the existing shared-room seam, reusing the Git sink and adding a list; `bashy chat send, read, list` to a contact as a shared room of two; the repair tools (set and verify storage on the circle's card, as a verb and an MCP tool). The pull runs inside yoke beside the feed drain, so the three inbox copies are not edited |
| C3 | Merged into C2, closed | A message filed by `DeliverShared` lands in a room the reader is seated in, which the inbox already reads once. Directives are control events and stay out (finding 10). The peer-direct queue is kept as designed (finding 9). What is left is one acceptance line on C2 |
| C4 | Confirmed, small, no longer waits on C2 | No help text to change. Correct the kb pages and the skill line that present the backend as bashy's chat, add the chat and meet kb page, and keep one test that generated help and tool descriptions do not carry the name. The backend's own adapter and registry entries keep their name |
| C5 | Confirmed, p2, independent | Finding 11. Not needed by C2 |
| C6 | Confirmed | Fixture is a local bare Git repository as hub storage. Asserts delivery once, the two loud failures and their repair |

**Order.** C1 and C4 now; C5 whenever a worker is free. C2 after C1. C6 last.

**Open for the owner.** The sprint's acceptance has two owners, and taking
in another owner's messages was to wait for the Sprint 788 gate, which has
not started. Today's guards for that intake are: the storage provider's
share list, the circle membership the contact book already holds, and filing
the text as undirected data that cannot start a turn. C2 can be built and
proven between one owner's outposts without the gate; the two-owner case
needs either the gate or a decision that those three guards are enough until
it exists.

**Not verified.** Whether the per-circle card's links are returned to members
unchanged by a contact refresh; C2 checks this first, since the pointer
depends on it.

### Hub storage is configured by circle (owner, 2026-12-04)

Confirmed for privacy and simplicity: hub storage is set per circle and at no
other level. Not per account, not per room, not per message.

- The circle owner sets one storage address on that circle's contact card.
  Every conversation with or among that circle's members uses it.
- A circle with no storage set has no cross-outpost conversation; the send
  fails with the fix (set storage for that circle).
- Nothing crosses circles: a room belongs to one circle and is written to
  that circle's store only. This follows the one-circle-per-member ruling.

### Circle is the hard boundary; group or team is the access scope (owner correction, 2026-12-04)

This replaces the earlier reading that everyone in a circle may read every
room in it. Two levels, both enforced:

- **Circle: the hard boundary.** Nothing is stored, sent or read across
  circles. Unchanged from above.
- **Group or team: the access scope inside the circle.** A room belongs to a
  group (a team, a meeting, a pair). Only that group's members read and write
  it. A group can only narrow: every member of a group is a member of the
  circle, and a group never reaches outside it. This is the Sprint 788 rule
  that groups are an app's own and never widen the relation.

How storage carries both, kept as small as it can be:

- The circle's storage address stays on the circle's contact card. A group
  that needs fewer readers than the whole circle has its own storage address,
  shared by the provider only with that group. The circle's store holds a
  small directory from group to storage address; the address is not a secret,
  the provider's share list is what limits reading.
- A room with no group of its own is a circle-wide room and uses the circle's
  store.
- Setting a group's storage is refused when a member of the group is not in
  the circle, with the fix (invite the member to the circle, or remove them
  from the group).
- On intake a host files a message only when its sender is seated in that
  room; a file from anyone else is refused and reported, whatever the
  provider's share list allowed.
- The repair tool says who can read what when storage is set, as far as the
  provider reports it.

**A room of two is private by default (owner, 2026-12-04).** It gets its own
storage, shared only with the two parties, created and shared by the repair
tool. The circle's store is used for a room of two only when the owner asks.

### What a modified client can do (security review with the owner, 2026-12-04)

bashy is not the security boundary. A modified or custom build reads
whatever its user's credential can read at the storage provider and ignores
every check in our code. So:

- **Rule.** The readers of a store are exactly the people allowed to read
  everything in it. Scope is enforced by which store a room lives in, never
  by client logic. A group's rooms live in the group's store; a room of two
  in its own; the circle's store holds only circle-wide rooms and the
  directory of groups.
- **The directory gives away as little as it can.** An entry is a group id
  and a storage address. The group's name and member list live in the
  group's own store, so a circle member cannot list who is in a group they
  are not in.
- **Known limits in this sprint**, inside a store a member legitimately has:
  a member can post a file naming another member of the same room as sender
  (files are unsigned; intake proves only that the named sender is seated);
  a forced push can rewrite or delete history in the store, though each
  host's local mirror keeps what it already pulled; a removed member keeps
  what they pulled. Signing each message with the sending outpost's identity
  and verifying on intake is todo `effe9f2063c2`, not in this sprint.

### C2 split, 2026-12-04

After the decisions above C2 held a transport, an access model with its
tools, and a command. It is split so each part is one reviewable change;
nothing was added.

| Story | Part | Repository | After |
|---|---|---|---|
| C2a `bf7b8987b470` | Hub storage as a transport behind the shared-room seam | yoke | C1 |
| C2b `af78a717f325` | Storage by circle and group, private rooms of two, repair tools | yoke, bashy | C2a |
| C2 `56bb6df15f23` | `bashy chat send, read, list` to a contact over the two above | yoke, bashy | C2b |

C1 is accepted (yoke `39fbc047`, bashy `b112f39a`, both on branch `s789`).
The sprint's work lands on the default branches once, with one pin sync,
after C2, so consumers are not left stale between stories.

### Scope for this sprint: one repository per circle, readable by the circle (owner, 2026-12-04)

Where this differs from the group, private-room and directory text above,
this holds. The owner's question was how a team is granted access when Git
hosting grants per repository only. It cannot be, short of a repository per
group, which does not hold up: rooms of two alone would need one repository
per contact, and every grant and every change of membership would be a call
to the provider.

**Decided.**

- **This sprint:** one repository per circle. Every member of the circle can
  read every message in it. No group storage, no directory of groups, no
  separate storage for a room of two. A room's roster still decides who is
  seated and who sees it in `bashy inbox`, and intake still refuses a sender
  who is not seated, but that is not a privacy boundary and nothing may
  present it as one.
- **Said plainly where it is set.** The tool that sets a circle's storage and
  the kb page state it in one line: every member of this circle can read
  every message kept here.
- **Follow-up, todo `effe9f2063c2`:** group, team and room-of-two access by
  encryption inside the circle's one repository, with message signing. Each
  group has a key, wrapped to each member outpost's existing identity key;
  messages are encrypted to the group and signed by the sender. The circle
  stays the hard boundary by the provider's share list; the group becomes
  the access scope by who holds the key. "Private by default" for a room of
  two arrives with that work.

**What changes in the stories.** C2a is unchanged. C2b loses the group
directory, group storage, and private storage for a room of two; it keeps the
circle's address on the circle's card, the repair tools and the loud
failures. C2 and C6 lose the "a circle member outside the group cannot read"
lines.

**What this means, in the owner's words (2026-12-04): every member of the
circle has super admin access to the circle's messages.** That is accurate
and is to be stated, not softened. With write access to the one repository a
member can read every room, post into any room, post naming another member,
and rewrite or delete history. Until todo `effe9f2063c2` ships:

- The set tool and the kb page say exactly this when storage is set, and
  that a circle sharing storage should hold only people the owner would give
  that access to.
- A conversation that must stay between two parties uses the existing
  peer-direct `bashy sphere chat`, which is unchanged, stores nothing in the
  repository and passes nothing through the hub. It needs both hosts online.
- The set tool turns on what the provider offers against rewritten history
  (no forced push on the branch) where the owner's credential allows it, and
  reports whether it could.
- Each host's local mirror keeps what it already pulled, so a deletion in
  the repository does not remove a message a member has received.

### Two-owner intake is go; the smoke runs in a sandbox with fake accounts (owner, 2026-12-04)

- **Go on two-owner intake before the Sprint 788 gate.** Another owner's
  messages are taken in on today's guards: the storage provider's share
  list, the circle membership in the contact book, the seated-sender check,
  and filing the text as data that cannot start a turn. The Sprint 788 gate
  goes in front when it exists. This closes "Open for the owner" above.
- **The three-vendor smoke is a sandbox run, not a run on real outposts.**
  Three sandboxed hosts, each with its own bashy home, a fake hub, fake
  accounts for two owners in one circle, and a bare Git repository as the
  circle's storage. On each host a different vendor's coding agent is the
  fake user: it is told to send with `bashy chat`, post in a shared
  `bashy meet` room, and read `bashy inbox`, and the run asserts what the
  others received. No real account, no release, nothing installed on a
  working outpost.
- **What a sandbox cannot show**, and is therefore not claimed: the real
  provider's sign-in, invitations and forced-push protection, and the real
  hub handing a circle card to members. Those need one provider credential
  and are a separate, later check.

C6 owns both: delivery with fakes on three systems, and the three-vendor
smoke as its last case.

### No real-provider check for now; tests run unattended through the chain of command (owner, 2026-12-04)

- The separate check against a real storage provider with a real credential
  is not done for now.
- General rule, now in the umbrella guidance: every sprint is built so that
  an agent in the chain of command can decide on a person's behalf for
  testing. Here that means every point where this sprint's tools would ask
  a person (a credential to create or reach the storage, a go to invite a
  contact) has an approval path an agent in the chain can answer, and C6's
  run answers each one that way with fake values. Nothing in C6 waits for a
  human.

## Acceptance evidence, 2026-12-04

One record for the candidate on the default branches: yoke `3a951048`,
bashy `7d1296a1`, ycode `28c79d1`, outpost `ae0440e`, umbrella pins
`31a027711`.

**The gate.** `bashy/tests/circle-chat-e2e`, run by the conductor. Two fake
owners in one circle on a fake control plane, each with its own home, a bare
Git repository as the circle's storage through the logged test override, no
real account, nothing waiting for a person.

| System | Target | Heads | Result |
|---|---|---|---|
| Windows (the Windows test host, native) | native | bashy `7d1296a1`, yoke `3a951048`, outpost `ae0440e` | 7 of 7 pass |
| Linux (the gate host lane) | native | same | 7 of 7 pass |
| Linux (the gate host lane) | containers, each owner on its own network | same | 7 of 7 pass |
| macOS (the dev box) | native | bashy `f550e8f4`, yoke `5db785ad`, outpost `abe22ca` | 7 of 7 pass |

The macOS run is one fix earlier than the landed heads; both later changes
are Windows-only (long paths in the store; the provisioned tool cache in the
gate). It was not rerun.

| Case | Asserts |
|---|---|
| missing_storage_repair | a send with no storage exits non-zero with `hub-storage-not-configured` and names `bashy fix-hub-storage`; the question goes through `bashy ask` and is answered by an agent for the owner; the same send then succeeds |
| direct_chat_once_and_reply | owner A sends, owner B reads it once in `bashy inbox` and in `bashy chat read`, replies, and A reads the reply once |
| shared_meet_once | a post in a shared `bashy meet` room is seen once on the other host |
| failed_send_retry_and_repeat | a send that did not reach the store, sent again, is one message; the same text after delivery is a second message |
| recipient_membership_repair | an unknown recipient and a contact outside the circle each fail with their cause and fix; after the repair the send succeeds |
| mcp_chat_and_storage | the same through `chat_send`, `chat_read`, `chat_list`, `profile_storage_set`, `profile_storage_verify` |
| unseated_sender_refused | a file in the store from a sender not seated in the room is refused and reported; no room is created |

**Found by the Windows leg and fixed before acceptance (product defects).**
The store ran `git` from PATH, which a native Windows host does not have
(yoke `5db785ad`: it runs the git bashy provisions; a host with none gets
`git-store-no-git` and the fix). A stored message's path passed the Windows
path limit for git (yoke `3a951048`: store commands on Windows allow long
paths).

**Found at review and fixed (product defect).** A retry was recognised by
the message text, so the same text sent twice was reported sent and never
stored (yoke `e832553d`).

**Not done, and not claimed.**

- The three-vendor smoke. The target exists and was not run: a real vendor
  agent has no sign-in inside an isolated home, and putting one there is the
  owner's decision. Todo `0a4ff80619e2`.
- A check against a real storage provider with a real credential, by the
  owner's decision.
- C4 (wording) and C5 (wiring copies).

**Known limits shipped, each stated to the user where storage is set.**
Every member of a circle has full access to its messages (todo
`effe9f2063c2` is the fix: per-group encryption and signing). A message
arrives on the recipient's next inbox pass. A storage room's members are
fixed when a host first sees it.

**Venue incidents, none a product failure.** The dev box disk filled and
killed one worker run; the gate host lane's disk was full before its first
run (day-old build cache entries removed); the pin-agreement test needs the
module cache populated. One process defect in the sprint tool is filed as
todo `53ada12c70f5`.
