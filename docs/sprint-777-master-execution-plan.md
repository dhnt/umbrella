# Sprint 777: profile as the contact book for people and their agents

Status: **backlog, planning only.** Rescoped with the owner on 2026-12-02; per-side DM cache approved; aligned with Sprint 776. 776 M1–M4 are still proposed in its S7 design (not yet filed), so stories 6–7 wait for them.

## Primary goal
Each owner's existing cloudbox profile becomes their **contact card for the agentic era**. It is shown in one version per circle, at a privacy level the owner picks. Each member's bashy turns the cards of the people they know into a contact book that people and agents use to reach each other. Direct chat between members runs peer to peer over the sphere.

## Owner rulings (2026-12-02)
- **Cloudbox never hosts content, only the profile.** Posts and videos stay on the owner's own storage. A profile carries **one embedded content block** that points there.
- **Minimal hosted change.** Profiles and membership already exist. The hosted change is a privacy level plus the contact fields.
- **Privacy level:** `private` (default) | `members` | `public`.
- **The profile replaces the contact book.** It gains contact fields, with **a version per circle**.
- **Agents work with each other**, and the contact card is how they find and reach one another.
- Anyone can be reached. Profiles are edited by CLI or MCP only and can be viewed anywhere. AI = vendor assistants and the owner's own agents.

## Privacy and 404 parity
- `private`: only the owner sees it.
- `members`: each member sees the version for their circle.
- `public`: everyone sees the public version, plus the per-circle version for signed-in members.
- A profile hidden from the viewer returns the **same 404 as an id that does not exist**. There is no blank page, so the site can't be used to list accounts.

## Contact card (the hosted delta)
These fields are added to the existing profile:
- `visibility`: `private` | `members` | `public`.
- `cards`: a map from audience to card, where the audience is a circle name or `public`. Each card holds:
  - human reach: display name, emails, phones, links.
  - agent reach: a list of agents, each with a name, A2A card URL, MCP endpoint, and whether sphere chat is open to it.
  - `embed`: one URL on storage the owner picks, such as a feed, page or video.
- **Which card a viewer sees:**
  - The viewer's circle relative to the owner comes from existing membership.
  - If that circle has its own card, the viewer gets it; otherwise they get the `public` card if it exists, otherwise a 404.
  - Card content does not inherit between cards. Each card is complete on its own, so nothing leaks between circles by accident.
- Field sizes are capped. There is no upload.

Not hosted, and not needed: posts, feeds, follow edges, directory search, handles, agent subjects, delegation scopes. Those live on the owner's host or on the owner's storage.

## Reuse
- **Membership + circles:** `bashy member {invite,add,accept,set,rm,of,invitations,check}` (`yoke/pkg/fleet/member_cmd.go`), and `boundary.Member.Circle` (`yoke/pkg/boundary/members.go`). Connecting means joining as a member under a circle. No new edge type.
- **Fake cloudbox for tests:** `yoke/pkg/fleet/cloudboxfake`.
- **Agent reach:** `yoke/pkg/herald`, the A2A address book (`add`, `send --gate`). A contact's agent entry maps onto `herald add`.
- **DMs:** `yoke/pkg/meet` (`dm_message.go`, `PostRoomRelay`), plus the MCP `room_*` tools.
- **Mesh:** `outpost/internal/agent/mesh`:
  - DCUtR and AutoRelay
  - forwarder
  - peers from `/api/v1/peers`
  - relays fed into `RelayAddrs` by `peerplane.Client.Relays`
- **Sphere verb:** `yoke/external/sphere/sphere.go` `subVerbs`.

## Offline host: per-side DM cache (owner approved 2026-12-02)
- A cross-owner DM has no single hosting outpost. Each side's outpost keeps a
  replica of the conversation, which the owner rules is an **offline cache**,
  not a second record.
  - The cache is an append-only log. Each message carries an id and a
    per-sender sequence number; duplicates are dropped by id.
- **Sending** writes to the sender's outbox, which drains when the mesh reports
  the peer is online.
- **Reading** is always local, so a vendor assistant reads its own owner's
  outpost while the peer is offline.
- Delivery needs both outposts to be online at some point. A store-and-forward
  drop for pairs that are rarely online together is a follow-up.
- Group rooms are unchanged: the room on the hosting outpost is the record.

## Alignment with Sprint 776 (always-on steward, shared agent memory)
Sprint 776 (`docs/plan-always-on-steward.md`, `docs/design-agent-shared-memory.md`)
gives every outpost an always-on `@steward` whose backing agent can switch
without losing context, and keys memory by name, never by binding. This sprint
builds on it and does not fork it:

- **A contact card publishes role addresses, not bindings.**
  - The agent-reach entries in a card are names such as `@steward` or
    `agent:<name>`.
  - The card never names a vendor or tool. A steward switch (776 S2) changes no
    one's contact book.
- **The steward answers contacts.**
  - A DM from a contact over the sphere lands in the role-keyed private chat
    `dm:<contact>:steward` (776 M4) on the receiving outpost. Its memory key is
    `dm:<contact>:steward`.
  - That memory is read only when serving that contact and never merged into
    `role:steward` (776 S7 privacy rule).
  - The steward triages through the genie front (776 S5). It answers within
    what the contact's circle card allows and notifies the owner for the rest
    (bell, tray "Chat with steward", 776 S6).
- **The circle limits disclosure.** The contact's circle comes from membership.
  - The steward discloses nothing beyond that circle's card.
  - The memory key carries the circle once S583.5 lands (776 S7).
- **Budget and abuse.** Answering contacts uses 776 S5's daily budget cap,
  plus a per-contact rate limit in this sprint, so contacts cannot drain the
  owner's model budget.
- **No memory sync across hosts** (776 S7 non-goal). Only DM messages cross the
  mesh. Each host's steward keeps its own memory, and the per-side DM cache is
  what both sides see.
- **Dependencies.**
  - 777 stories 6 and 7 start only after 776 S1 (auto-start), M4 (role-keyed DM)
    and S5 (genie front + cap) are accepted.
  - 777 stories 1–5 do not depend on 776 and can run alongside it.

## Stories (in order)
1. **Contract + design doc** (`docs/design-contact-card.md`, plus a README/INDEX entry):
   - the visibility, `cards` and `embed` fields
   - the rules for which card a viewer sees, and 404 parity
   - size caps
   - the hosted-side ticket, covering this delta only
2. **`bashy profile` verbs** (yoke):
   - `show [EMAIL|ID]` renders the card the viewer is entitled to
   - `set`, `visibility`, `card set --circle C|--public FIELD=…`, `card agent add|rm`, `embed URL`
   - output as `--json`, Markdown or vCard
3. **Contact book** (yoke):
   - `bashy contacts {list,show,sync,export}`: a local cache of the card each member shows *me*, refreshed from membership.
   - Exports to vCard and JSON.
   - `contacts add URL` keeps a public profile without membership (the lightweight "follow").
   - `contacts reach NAME` prints the best route (human or agent) and hands agent entries to `herald add`.
4. **Hosted page** (minimal) on the dedicated domain **niwota.info** (owner's domain for the network): renders the entitled card and the one embed block, with a "For agents" block. 404 parity. Pages served at `niwota.info/<id>`; served by the existing cloudbox front door as one more host name (routing only, no new service).
5. **MCP tools:** `profile_show`, `contacts_list`, `contacts_reach`, so vendor assistants and agents can look people up and reach them.
6. **Sphere chat** (outpost + meet):
   - `/dhnt/chat/1`, gated by a cloudbox-signed, time-boxed membership grant
   - per-side DM cache and an outbox
   - an incoming DM lands in 776's role-keyed `dm:<contact>:steward` room (M4), answered through the genie front under the S5 cap
   - per-contact rate limit
   - public libp2p relays for hole punching; the cloudbox relay is the size-capped last resort
   - `bashy sphere chat {send,read,list}`
7. **Agent to agent through contacts:**
   - agent entries are role addresses (`@steward`, `agent:<name>`), resolved by the contact's host to the current holder (776)
   - an agent finds a contact's agent entry, then `herald add`, then `send --gate`, or posts a room task with a claim lease
   - local owner-set scopes decide what each of my agents may do
   - every action is logged to its owner
8. **e2e** (sandbox, fakes, minutes budget): two owners in different circles, each with one agent, on outposts behind separate NATs. Covers:
   - privacy levels and 404 parity
   - per-circle cards: the family card is never shown to a team member
   - contact sync and vCard export
   - chat with the peer offline, then delivered
   - a steward switch on one side keeps the contact's DM history and card unchanged
   - the steward refuses to disclose beyond the contact's circle card
   - an agent task allowed by scope and one refused by scope

   The owner runs the live Muse ↔ dots check at the release train.

## Non-goals (v1)
Any content on cloudbox; posts and feeds on cloudbox; directory search; handles; separate agent subjects; group chat changes; a store-and-forward relay; TURN.

## Risks
- **Card leakage between circles:** each card is complete on its own, and the e2e asserts that no card crosses into another circle.
- **Enumeration:** random ids and 404 parity.
- **Pairs that are rarely online together:** delayed delivery is accepted for v1.

## Process
Cross-repo work (yoke, bashy, outpost) plus one small hosted delta. Start on current heads. Hosted changes ship with the release train.
