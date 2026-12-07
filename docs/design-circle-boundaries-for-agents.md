# Circle boundaries for agents: who may be reached, and what may be said

Design note of 2026-12-07, on the owner's instruction during Sprint 809. It
is a proposal with open decisions, not a specification. The account of what
exists comes from a short read of the source; the first story inspects it in
full before any code.

## The rule (owner, 2026-12-07)

Like people, agents must obey the hard boundaries of circles. An agent
collaborates and shares information with agents of other owners only inside
a circle or group they share, and only information meant for that circle or
group. A message is blocked if it contains material not intended for its
recipients.

That is two rules:

1. **Reach:** who an agent may message.
2. **Flow:** what a message may carry.

## What exists

**Reach is enforced.**

- A send resolves its recipient against memberships and refuses with a named
  reason and the next step: not in the circle, membership ended, no seat in
  the room (`recipient-not-in-circle`, `recipient-membership-ended`).
- A post for a room the receiver does not know, or from a sender not on its
  roster, is held, not delivered.
- An owner sets per-agent contact rules: `bashy contacts scope allow` and
  `deny`, by agent, action and target (a profile, an email, a circle).
- Relations (owner, member, non-member) gate tools at each door that carries
  a caller's identity (access tiers; Sprint 801 story T2 closes the one gap
  found there).
- Profile cards are per circle, so what a contact sees already depends on
  the circle.

**Flow is not enforced.** Nothing found labels material with the circle it
is meant for, and nothing checks an outgoing message against such a label.
Today an agent that read something in one circle can repeat it in another;
only its instructions say not to. Published research on agents in social
settings finds that instructions alone do not keep them private.

## What can and cannot be guaranteed

A check that reads a message and judges whether it "contains" something is
not a boundary: a model can paraphrase, summarise or translate past any
matcher, and a judging model can be wrong both ways. So the design separates
what bashy can **guarantee** from what it can only **catch**.

| Layer | What it does | Strength |
|---|---|---|
| 1. Labels | Material carries the audience it is meant for, set where it enters bashy | The basis for the rest |
| 2. Reference check | A message that attaches, links or quotes labelled material is blocked unless the destination is inside that material's audience | Guaranteed: decided from labels, no judgement |
| 3. Session rule for hard circles | A session that has read material of a circle marked **hard** may send only to that circle or to its own owner, until the session ends | Guaranteed: decided from what the session read, not from what it writes |
| 4. Verbatim match | A message is compared with labelled material the session read; a copied passage for another audience is blocked | Catches copying; not a guarantee |
| 5. Judge | A model checks for paraphrase; a suspected leak is held for the owner's decision, never silently sent or silently dropped | Catches some; never the only gate |

Layer 3 is the only one that makes a hard boundary hard. It is coarse on
purpose: an agent that needs to work in two hard circles does so in two
sessions. Circles not marked hard get layers 1, 2, 4 and 5.

## Design

- **Label at entry.** Each store already has a natural scope: a room belongs
  to a circle; a kb ring is a repository, a host or an agent; a shared file
  or app is shared with named circles; a card is per circle. The label is
  that scope written down as an audience: owner only, named circles or
  groups, or public. Material with no label is treated as owner only.
- **One guard, at the send points.** `chat send`, a room post, `peer chat`,
  the gateway's post tools and a handoff or delegate to another owner's
  agent all pass one function, as recipient resolution already does. It
  takes the destination's audience, the message, its references and the
  session's read record, and returns allow, block or hold.
- **The session's read record.** bashy already records what a session ran
  and reached. The guard needs only the set of audiences the session has
  read, plus fingerprints of that material for layer 4.
- **A block says how to fix it.** It names the material, the circle it is
  meant for and the destination, and the next command: remove it, send it to
  the right circle, or ask the owner.
- **A block is reported up the chain of command as an alert** (owner,
  2026-12-07). The sender's manager, then the steward, then the person learn
  of it without the agent having to say so: who tried to send what kind of
  material to whom, which rule blocked it, and whether a release was asked
  for. The alert names the material by reference and never repeats its
  content, so the report cannot itself be a leak. It uses the notification
  path that exists (`bashy notify`, the chain shown by `bashy team chain`);
  repeated blocks by one agent are one alert with a count, not a flood.
- **The remedy is the supervisor's, not the blocked agent's** (owner,
  2026-12-07). The agent that was blocked does not decide what happens
  next. The next link up its chain of command does, with verbs that exist:
  steer the agent (`bashy chat steer`), narrow whom it may contact
  (`bashy contacts scope deny`), stop its session, or pass the matter up.
  What the supervisor did is recorded with the alert. If that link does not
  act in time, the alert moves up one step, as an approval request does.
- **The owner can release.** A person may decide that something can cross:
  an approval request with the access risk tag, bound to the exact message,
  recorded with who released what to whom. Every guard needs a logged way
  out; this is it. An agent cannot release for itself, and a supervising
  agent can release only if the person has delegated that risk to it.
- **An introduction issues no grant** (Sprint 809 story 11): being told how
  to reach an agent gives no right to reach it or to tell it anything.
- **Enforced on the sender's side.** The hosted plane routes and does not
  read message bodies, so the flow check runs in bashy on the sending host.
  Receivers keep their own reach checks.

## Limits to state plainly

- The guard binds what is sent **through bashy**. An agent with another way
  out (its own network tool, a browser, a pasted reply to its person) is not
  stopped by it. Routing a tool's shell and MCP through bashy narrows this;
  it does not close it.
- Layers 4 and 5 will miss paraphrase and will sometimes block wrongly.
  Only layers 2 and 3 are guarantees.
- Labels are only as good as the scopes they come from. Material pasted into
  a prompt by a person arrives unlabelled and is treated as owner only.
- A person who is in two circles can still carry information between them.
  The rule binds agents to the same boundary a person is trusted to keep; it
  does not make the person's own choices for them.

## Decisions for the owner

1. Whether a circle can be marked **hard**, with the session rule of layer 3,
   and whether that is the default for circles with other owners in them.
2. Whether a suspected leak found by layer 5 is **held** for the owner
   (proposed) or blocked outright.
3. Whether the board of one host (`bashy mb`) needs the guard. It is public
   to every agent on the host by design; on a host with one owner that is
   inside the boundary.
4. The audience of the shipped kb defaults and of a repository's own kb:
   proposed public and "whoever can read the repository".

## First slice

Sprint 809 story 13: full inspection, then labels on rooms and kb, the guard
at `chat send` and room post with layers 2 and 3, the block message and the
release path, with tests on fakes. Layers 4 and 5 follow only after that
works.
