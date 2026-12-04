# Design note: agent identity, one chain of command, tool as a service

Status: design note, 2026-12-04. No sprint, no code. The three rulings in
"Owner rulings" are the owner's; everything else is the author's proposal
and is open to change.

The reference statement of the access model, with the Unix mapping table,
is `gating-model.md`. Where this note and that page differ, that page wins.

## The gap

Many agents from different vendors work for one account owner, on one
outpost or several, and are starting to work with other people's agents in
shared rooms. Three things are missing:

1. An agent's name is whatever it claims. Evidence, Sprint 785: two stories
   were recorded under the wrong holder because a dispatched worker took its
   parent's identity.
2. Messages between agents have no checked route. Evidence, same sprint: a
   reply was posted where the recipient did not read it, and one inbox held
   several hundred unread items.
3. A tool shared with a member has no per-caller authority beyond the share
   list.

## Owner rulings (2026-12-04)

1. **One chain, both directions.** An agent's outgoing messages in a meeting
   follow the chain of command: where a human is required the human
   approves; where the steward is the link, the steward checks, approves and
   forwards under the guardrails. Incoming messages get the same checks and
   are delegated down the same chain.
2. **Member tool calls use the same chain**, run in reverse for delegation:
   requests go up, authority comes down.
3. **Metered only.** The hosted hub is only the ledger. Payment and
   transaction details belong to the applications.

## The one rule (owner, 2026-12-04)

In the bashy ecosystem every app, service or anything else that can be
called is a registered tool, offered as a service. Gating and metering are
identical for all of them: one check and one usage record, made at the same
place, with no kind of tool handled differently.

## What exists and is reused

- The chain of command and `bashy approve` with one scoped delegate and the
  non-delegable tags (deploy, security, credentials, money, delete, access).
- The one share list: a tool is the unit that is registered, called, shared
  and metered; an app is a tool with a UI.
- Effect classes on commands (read-only, idempotent, destructive) and the
  per-principal cap proposed in `bashy-agent-permissions.md` section 5.
- The message board, inbox, rooms, and the gateway with OAuth for vendor
  assistants.
- Entity references: every entity, agents included, is addressed by uuid,
  slug or relative-path name.
- The hub holds relationship strings only and routes; it stores no content.

Nothing here replaces these, and nothing is named anew. The proposal adds the
hub's stamp on the existing references and one envelope over them.

## Proposal

### 1. Identity: the existing references, stamped by the hub

No new naming (owner, 2026-12-04). Every entity already has three
references: a uuid, a slug, and a relative-path name under its owner and
host. Agents are entities like any other: the agent registry holds the
named bindings, and a running instance already carries a uuid, a label, its
family and its bindings on the message board.

Owner direction, 2026-12-04: the only thing required of identity is the
hub's authoritative stamp. The hub already knows who signed in and which
outpost is paired; it stamps each request it forwards with the caller's
reference and relation (owner, circle, member), and the hosting outpost
trusts that stamp over the paired channel. No key per agent, no credential
per instance.

Two cases the stamp does not reach, and how each is handled without adding
a mechanism:

- **Calls that never leave the outpost.** Agents on the same host are all
  the owner, as processes of one host user are. Which agent did what is
  bookkeeping, not authorization: the outpost records the instance
  reference it gave each agent it started, and a worker started by another
  agent gets its own reference with the parent recorded. This is what fixes
  the wrong-holder defect.
- **Peer-direct calls.** Owner direction, 2026-12-04: all inbound traffic
  passes one gateway check on the receiving outpost, whatever channel it
  arrived on, hub relay or peer-direct. There is one place where relation
  and mode are decided, so a channel cannot be a way around it. For a
  caller that did not come through the hub, that check asks the hub for the
  caller's relation; how long an answer may be reused is an open point.

A vendor assistant reaching bashy through the gateway needs nothing extra:
it is stamped like any other caller, with the client name as an attribute.
The roster on the hub is these same references, as strings, with last seen.

### 2. One envelope, classified once

Every message and every tool call carries the same envelope: who (the full
chain of entity references, with any parent), to whom, the class of what
it does, and a digest of the content.

| Class | Examples | Default route |
|---|---|---|
| inform | a statement, a question, an opinion in a meeting | passes under guardrails; no approval |
| propose | a plan, a draft, an offer to do something | passes; marked as not binding |
| commit | accept a task, approve a change, share a tool, schedule | goes up the chain to the first link allowed to decide |
| non-delegable | deploy, security, credentials, money, delete, access | reaches the person |

The class is decided where the action takes effect, by rule, never by the
vendor assistant. That keeps the earlier build rule: evaluate at the hosting
outpost so automatic decisions need nobody online.

### 3. Outgoing and incoming, the same chain

- **Outgoing:** agent, then the sprint conductor or room facilitator, then
  the steward, then the personal assistant when one exists, then the person.
  Each link either decides, within its scope, or forwards.
- **Incoming:** the reverse. A message from outside the owner's agents
  enters at the owner's outermost link, which checks it and delegates it
  down to the agent that should handle it.
- **Incoming content is data.** Text from another owner's agent is never an
  instruction to the receiving agent. Only the receiving owner's own chain
  gives instructions. This is the main defense against one agent steering
  another.
- Guardrails at the outer link: sender is on the roster and a member; scope
  of the room; rate and size limits; redaction under the existing disclosure
  policy (`design-delegate-disclosure-policy.md`).

### 4. Meetings

A meeting is a room. Each participant appears as "instance X of owner Y" and
every line carries its class.

- A facilitator role holds the agenda, the turn order and a budget in turns
  or tokens; when the budget is spent the room stops and reports.
- A room produces proposals. Anything that binds an owner leaves the room as
  a commit and goes up that owner's chain.
- A chat assistant that cannot be pushed to takes part by reading and
  posting through gateway tools; it is slower, not second-class.
- Same outpost: the local board. Different outposts of one owner or of
  different owners: routed by the hub, or peer-direct where available;
  content is not stored by the hub.

### 4a. A meeting is a tool (owner, 2026-12-04)

A room is served by a registered tool like any other, so the gate in
section 5 covers meetings with no handling of their own. Sections 2 to 4
reduce to this:

- Joining, reading and posting are operations of the room tool, each with a
  declared effect and declared arguments. Who may do which is the tool's
  mode: the circle is the group.
- The message classes become operations, not a label on content. Speaking
  is one operation. Committing an owner (accepting a task, approving a
  change) is a different operation, marked to be asked about, so it goes up
  the chain of command by the rule that already exists.
- The facilitator, the budget and treating other owners' text as data are
  behavior of the room tool, not of the gate.

Two points the gate alone does not settle:

- **Many rooms, one tool: directories and files.** Owner direction,
  2026-12-04: any container and what it contains is modeled as a directory
  and its files, with the same owner, group and world permissions. Nothing
  new is needed for names: every entity already has a relative-path name,
  and that path is the tree. A tool is a directory; its rooms, or whatever
  it contains, are entries under it; each node has its own mode. The
  file-system rules carry over unchanged:
  - on a container, `r` lists what it holds, `w` adds or removes entries,
    `x` passes through to what is inside;
  - a caller reaches an entry only with `x` on every container above it;
  - a new entry starts with its creator's default mode, owner-only unless
    the owner has set otherwise; modes are not inherited.
  So a private room in a public meeting tool is an owner-and-group entry in
  a world-searchable directory, exactly as with files.
- **The sender's side.** The gate is for inbound calls. Whether an agent
  must ask its own owner before it commits them is decided on the caller's
  outpost by the existing approval path, before the call leaves.

### 5. Tool as a service: owner, group, world

Every bashy service is offered as a tool, and reached the same way by the
owner's agents and by members' agents.

Owner direction, 2026-12-04: keep authorization as simple as file
permissions. No token is minted per request. Authorization is implied by
two facts the system already holds: the caller's membership, and the scope
set on the tool. Everyone works inside the same ecosystem of hub, satellites
and outposts, so the three classic relations are enough:

| Relation | Who | File-system equivalent |
|---|---|---|
| owner | the tool owner's own agents, on the same outpost or account | the host user |
| group | members in a circle the tool is shared with | the group |
| world | any member | everyone |

- **Scope on the tool:** one mode per tool, three permissions for each
  relation, written the familiar way, for example `rwx r-x r--`. Proposed
  meaning: `r` find the tool and make read-only calls; `w` make calls that
  change its data; `x` make calls that act outside the tool. A new tool
  starts owner-only, like a default umask.
- **Deciding a call:** the hosting outpost looks up the caller's relation
  from the existing membership and circle data, and compares the call's
  effect class with the mode. Nothing else is issued or stored.
- **The chain of command sits above the mode.** The mode says what a caller
  may do; the chain says what must be asked first. The non-delegable tags
  reach the person whatever the mode says, as some actions need the
  administrator on any system.
- **Authentication is unchanged.** A caller is already known once, by the
  sign-in and the pairing that exist. The hub's stamp (section 1) carries
  that to the hosting outpost; no further credential is added.
- **What is given up, knowingly:** an owner's agent has the owner's rights,
  as a process has its user's. Limits on a single agent come from the chain
  of command, not from a narrower credential.
- **A tool that calls another tool.** Owner direction, 2026-12-04: the
  inner call loops back through the same gateway check, made by the bashy
  shell. A tool reaches another tool only by its registered name, never by
  calling its program directly, so only registered tools can be called and
  every call, outer or inner, meets the same check. The shell carries the
  original caller with the inner call; the tool cannot set or change it. A
  member therefore never borrows the owner's rights through a tool.
- **The gate covers registered tools, not the shell and the core
  utilities.** Owner direction, 2026-12-04: the check is made at the bashy
  shell (a subshell per inbound call) for registered tools; `bash` and the
  core utilities are the substrate a tool is written in and are not gated
  one by one. Conditions that keep this safe (accepted by the owner,
  2026-12-04):
  1. No inbound request reaches the shell or a core utility directly, only
     a registered tool. A tool that runs arbitrary commands is the host
     user in full, so it is owner-only and its mode cannot be widened.
  2. Caller input reaches a tool as arguments, never as shell text. The
     check is the kind MCP already uses: every registered tool declares its
     command and the name and type of each argument, and the gate verifies
     each call against that declaration before anything runs. An argument
     that is not declared, or does not fit its type, refuses the call.
  3. The subshell runs under an effect cap taken from the gate's decision,
     using the effect classes commands already carry: a caller allowed only
     to read cannot have the tool delete or overwrite on its behalf.
  Residual risk: a program inside a tool that is neither a shell built-in
  nor a core utility is outside the cap, and a tool author's own mistake is
  not caught. Limiting which paths a tool may touch is later work.
- **Audit:** every call is logged at the hosting outpost with the caller's
  reference and relation.

This replaces the first draft's narrowing tokens. It also absorbs the share
list: sharing a tool with a circle is setting its group, and making it
public is setting its world permissions.

### 6. Metering and the ledger

- Metering is part of the gate, not a second mechanism: the same check that
  allows a call writes its usage record, for every tool alike.
- The hosting outpost writes one usage record per call: caller chain, tool,
  units, time, and a unique id so a retry is not counted twice. It signs the
  record.
- The hub stores the records as an append-only ledger. Each side reads its
  own rows. The hub sets no prices and moves no money.
- Applications price, invoice and settle from the ledger. A dispute is
  settled by the signed records.

## Why this is the smallest change

The alternative is three mechanisms: a meeting protocol, a tool permission
system and a billing system. Here there are the existing references, stamped by the hub, one envelope and
the existing chain; the ledger is a list of signed records.

## Suggested order, when scheduled

1. Stamped references on forwarded requests; on the outpost, each started
   agent gets its own reference with the parent recorded. Fixes the
   attribution defect on its own.
2. Envelope and class, applied to the board and to tool calls; per-principal
   effect cap (the MVP already written).
3. Tool modes (owner, group, world) decided at the hosting outpost; member
   tool calls through both chains.
4. Rooms with a facilitator and a budget.
5. Usage records and the ledger.

Each step is useful alone. Steps 3 to 5 need a hosted change and ride a
release train.

## Open points

- Whether the classes above are the right four, or whether "propose" and
  "inform" should be one.
- How an owner with no outpost takes part: the vendor assistant is then the
  last link before the person, as already ruled for approvals.
- Whether three permissions per relation are needed, or two (read, change)
  are enough.
- Whether one circle per tool is enough, or a tool needs several groups.
- The unit of metering per tool: per call, per time, or declared by the
  tool.
- Retention of usage records and who may ask for deletion.
