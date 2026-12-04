# Design note: agent identity, one chain of command, tool as a service

Status: design note, 2026-12-04. No sprint, no code. The three rulings in
"Owner rulings" are the owner's; everything else is the author's proposal
and is open to change.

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

Nothing here replaces these, and nothing is named anew. The proposal adds a
check on the existing references and one envelope over them.

## Proposal

### 1. Identity: the existing references, verified

No new naming (owner, 2026-12-04). Every entity already has three
references: a uuid, a slug, and a relative-path name under its owner and
host. Agents are entities like any other: the agent registry holds the
named bindings, and a running instance already carries a uuid, a label, its
family and its bindings on the message board.

What is missing is only that a reference is not yet checked against the
process that uses it:

- The outpost that starts an agent binds the instance uuid to a key and
  vouches for it, so a reference cannot be claimed by another process.
- A worker started by another agent gets its own instance reference with its
  parent recorded, never the parent's. This removes the wrong-holder defect.
- A vendor assistant reaching bashy through the gateway is an instance too,
  vouched for by the hub's sign-in, with the client name as an attribute.
- The roster on the hub is these same references, as strings, with last
  seen.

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

### 5. Tool as a service

Every bashy service is offered as a tool, and reached the same way by the
owner's agents and by members' agents.

- **Who you are** is proven by the hub: the person's sign-in and their
  membership.
- **What you may do** is decided by the outpost that hosts the tool, from
  three existing inputs: the share list (who), the effect class of the call
  (what kind), and the chain of command (what must be asked).
- **Tokens:** short-lived, bound to one instance and one tool or outpost,
  and bound to the caller's key so a copied token is useless. No OS
  password, ever.
- **Delegation comes down narrower.** A link can hand the next link a token
  with fewer tools, fewer effect classes or a shorter life, never more. The
  token names every link it passed through.
- **A member's call:** it leaves through the member's chain (the member's
  side decides whether its agent may ask), enters the owner's chain at the
  outer link, and is allowed automatically when it is inside the share
  scope, passes the checks and carries no non-delegable tag. Otherwise it
  goes up the owner's chain.
- **Audit:** every call is logged at the hosting outpost with the full
  chain.

Standards to use, not invent: OAuth 2.1 as the gateway already does;
resource indicators so a token is good for one audience; token exchange for
"on behalf of" with the actor chain; proof-of-possession for sender binding;
protected-resource metadata for discovery. Whether each fits the current MCP
authorization rules is to be checked before any story is written.

### 6. Metering and the ledger

- The hosting outpost writes one usage record per call: caller chain, tool,
  units, time, and a unique id so a retry is not counted twice. It signs the
  record.
- The hub stores the records as an append-only ledger. Each side reads its
  own rows. The hub sets no prices and moves no money.
- Applications price, invoice and settle from the ledger. A dispute is
  settled by the signed records.

## Why this is the smallest change

The alternative is three mechanisms: a meeting protocol, a tool permission
system and a billing system. Here there are the existing references, now verified, one envelope and
the existing chain; the ledger is a list of signed records.

## Suggested order, when scheduled

1. Verified references: instance keys, parent recorded, roster. Fixes the
   attribution defect on its own.
2. Envelope and class, applied to the board and to tool calls; per-principal
   effect cap (the MVP already written).
3. Member tool calls through both chains; narrowing tokens.
4. Rooms with a facilitator and a budget.
5. Usage records and the ledger.

Each step is useful alone. Steps 3 to 5 need a hosted change and ride a
release train.

## Open points

- Whether the classes above are the right four, or whether "propose" and
  "inform" should be one.
- How an owner with no outpost takes part: the vendor assistant is then the
  last link before the person, as already ruled for approvals.
- The unit of metering per tool: per call, per time, or declared by the
  tool.
- Retention of usage records and who may ask for deletion.
