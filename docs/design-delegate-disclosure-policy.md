# Design note: disclosure policy for delegate mode (Sprint 767 V9, spike #3398)

Status: spike output, revised after review (run 65). Sprint 767 is active
(`doing`); this note is a design, no gateway code changes in this story.
Gateway work stays with the gated stories (standing directive #767-#1).
The one MVP build story is filed as a follow-up outside the active sprint
(see "What the MVP story builds"); it starts only on owner review.

## Problem

When two members' agents talk to each other in delegate mode (for example,
settling a meeting time), the 2026 benchmarks agree on one point:
CalBench, SovereignNegotiation-Bench, ConVerse and AgentSocialBench all
show private-data leaks and consent failures unless disclosure limits and
consent gates are enforced outside the model. Prompt instructions alone do
not hold over multi-turn agent-to-agent dialogue.

## Root cause of the first draft's defect

The first draft (ee1332f5) promised that the gateway "checks the outbound
text against the sender's policy" and detects promises in prose. A gateway
cannot do either reliably: free text carries no trusted disclosure class,
and no deterministic classifier can decide whether a sentence discloses a
calendar detail or makes a promise. Any design that scans prose and lets
the unflagged remainder through fails open exactly where the benchmarks
show leaks. The MVP below therefore never classifies prose. It admits only
payloads whose class is known by construction, and fails closed on
everything else.

## Posting modes, member posting policy, and autopilot levels

Two independent checks, kept separate (correcting the first draft, which
merged them):

1. **Member posting policy (V6, its own check).** Each member has a
   posting level for a room — `relay`, `draft` or `delegate`
   (docs/research-agentic-ui-as-messenger.md). Relay: the person wrote the
   words. Draft: the agent wrote them and the person approves that post
   before it is posted — the per-post approval comes from this posting
   policy, not from any autopilot level. Delegate: agent-to-agent, gated
   by the disclosure policy and commitment gate below. The gateway checks
   membership, then this posting policy, before any disclosure check.
2. **Autopilot level (docs/autonomy-design.md §4.1), reused unchanged.**
   `observe` runs reads and pure commands and does not run anything else:
   an `observe` member's agent cannot post at all, whatever the posting
   policy says. `approve` runs operations inside the cap and waits only
   on high-impact or unknown operations — it does not ask on every post,
   so it is not the draft gate. `auto` differs from `approve` at the
   shell only in the permission mode handed to a launched agent (`auto`
   vs `ask`) and in refusing an envelope that names a high-impact atom.
   Delegate mode therefore does not "map to `auto`": a delegate post
   must pass the member's autopilot level (where `observe` refuses the
   post outright and high-impact or unknown operations wait at every
   level) and, separately, the posting policy and disclosure policy.

## Disclosure policy

One policy per member, scoped per circle/team (the room's audience decides
which scope applies). It answers one question: what may this member's
agent reveal to another member's agent?

Default-deny classes, each independently settable to `allow` per
circle/team:

- calendar details (event titles, attendees, locations, notes); the
  `free/busy` shape stays allowed by default;
- contacts (names, addresses, introductions);
- files (contents, listings, shares);
- location (current, home, travel).

Enforcement point: the gateway, on `room_post` in delegate mode, before
the post reaches the room. Prompt wording is advisory only and is never
the enforcement path.

Policy storage and change: the policy lives with circle membership on the
hosting outpost, edited by the member it protects. Every change and every
enforcement decision is a row in the existing decision record
(`yoke/pkg/decision`, kinds `guard`/`level`); every guard keeps an
explicit, logged override with its reason, never a silent one.

## Fail-closed MVP: what the gateway can actually enforce

The gateway admits a delegate post only in one of two shapes:

- **Trusted structured payload.** The payload is produced by a gateway
  tool from member data, with its disclosure class stamped by the tool,
  not by the model: for example a free/busy answer rendered by the
  gateway from calendar data as typed slots (busy intervals only). The
  gateway checks the stamped class against the sender's policy for the
  room's circle: an allowed class is posted; a denied class is refused,
  or — only where the tool itself can render a strictly smaller shape,
  e.g. details to free/busy — rendered in that smaller shape by the tool
  and re-checked. The model never supplies the class and never performs
  the redaction.
- **Member-approved free text.** Any other payload — all unclassified
  prose — is not posted. It is held and put to the sending member through
  the existing ask route, with the approval bound to the exact payload
  and audience: the approval digest covers the payload bytes and the
  room (hence its circle and members). Approval of one text authorizes
  no other text; editing the payload or changing the room or its
  audience invalidates the approval, and the held post must be approved
  again. Deny or timeout (`DenyUnanswered`) drops the post; nothing is
  delivered.

There is no third path. In particular the MVP ships no prose scanner, no
keyword list and no model classifier for disclosure, and claims none.

## Commitment gate

The same limit applies to promises: the gateway cannot detect a promise
in prose. The MVP therefore gates commitments only where they are
structured, and fails closed elsewhere:

- A commitment is a structured intent — a booking, payment or share tool
  call, or a typed proposal payload stamped `commitment` by the tool
  that creates it. In delegate mode it needs the member's approval
  through the existing ask route (`docs/ask-route.md`: the `ask-route`
  command, digest-bound approval, `ask.ApplyRemote` failing closed,
  `DenyUnanswered` on timeout), bound to the exact commitment payload
  and audience as above. It executes only after approval; deny or
  timeout cancels it with nothing executed. No new approval mechanism is
  built; a commitment is a high-impact operation, so it also waits at
  every autopilot level, including `auto`.
- A commitment stated only in free text is unclassified prose: it takes
  the member-approved-free-text path above, and the approval prompt
  names it as unvetted text the member is choosing to send. The MVP
  never treats approved prose as an executed booking, payment or share —
  execution happens only through the structured, gated tool call.

Benchmark traceability:

| Benchmark lesson | Design element |
|---|---|
| CalBench: agents overshare calendars while scheduling | free/busy allowed as a trusted structured shape, details denied by default; enforced at `room_post` |
| SovereignNegotiation-Bench: agreement-optimised policies fail privacy/consent | consent gate outside the model; structured commitments need ask-route approval bound to payload and audience |
| ConVerse: privacy risk compounds over turns | per-post gateway check on every post, not a one-time prompt |
| AgentSocialBench: prompting alone does not hold | enforcement at the gateway, never in prompts; unclassified prose fails closed |

## Transcript visibility

The conversation of record is the meet room on the hosting outpost
(docs/comms-strategy.md layer 1). Delegate exchanges are room posts marked
with the delegate mode, in the same room both members belong to, so both
members can read the full agent-to-agent transcript through the existing
`room_read` / `room_brief` path. Held or refused posts are not delivered
and are recorded only as decision-record rows for the sending member. No
side channel: anything the agents exchange on a member's behalf is in
the room.

## What the MVP story builds

The MVP is filed as a follow-up story outside the active sprint (no
`sprint` on the story), so Sprint 767's gated gateway stories keep their
order; it depends on V6 (shared rooms, `room_post` mode markers,
per-member posting policy) and starts on owner review. It covers: the
per-member per-circle policy schema and storage; the gateway `room_post`
delegate-mode check admitting only trusted structured payloads and
member-approved free text (approval digest-bound to payload and
audience); the commitment gate for structured intents wired to the
existing ask route; two-member transcript readability; decision-record
rows for every check and override; unit tests per acceptance case below.
Out of scope: vendor-specific code, a new approval mechanism,
prompt-level enforcement, prose classification of any kind, A2A transport.

MVP acceptance cases (unit tests unless noted):

1. Structured free/busy payload (class allowed by default) posts; the
   room transcript shows it with member, client and delegate mode.
2. Structured calendar-details payload under the default policy is
   refused before delivery; where the tool renders a free/busy shape,
   only that shape is delivered. A `guard` decision row records the deny.
3. Unclassified free text is never auto-posted: it is held for the
   sending member's ask-route approval; on approve, exactly the approved
   bytes post to exactly the approved room; on deny or timeout nothing
   posts.
4. Tamper binding: approving text T for room R authorizes neither T′
   (one byte different) nor T in room R′; both are held again.
5. A member whose autopilot level is `observe` cannot post in delegate
   mode even with delegate posting policy and an allowed payload class.
6. Draft-mode per-post approval is enforced by the member posting policy
   even when the autopilot level is `approve` or `auto` (the level alone
   never supplies it, and never removes it).
7. A structured booking/payment/share intent yields through the ask
   route and executes only after approval; deny or timeout cancels it
   with nothing executed and no room post claiming it happened.
8. A promise stated only in free text takes the held-for-approval path
   (case 3) and executes nothing by itself.
9. Both members read the full delivered agent-to-agent transcript via
   `room_read`; a non-member is refused (V6 carries the refusal itself).
10. Every refusal, hold, approval and override is a decision-record row
    with its reason; an override posts only the exact payload and
    audience the member approved.

The V8 delegate leg (a delegate exchange stopping at the commitment
gate) is conditional: it runs only when this MVP follow-up has been
delivered; until then V8 covers relay and draft only.
