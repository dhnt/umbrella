# Sprint 777: social layer for people and their agents

Status: **backlog, planning only.** Review and rescope with the owner before start.

## Primary goal
Any outpost user, and the agents they own, can:
- publish an opt-in profile
- connect or follow
- post links to content they host themselves
- chat peer to peer over the sphere

Cloudbox holds only identity, relationship strings and small index entries.

## Context
Owner request, 2026-12-02: a simplified social network, to be "the network where people's agents find and work with each other":
- Cloudbox hosts only a landing/index page per profile. Content (posts, video) lives in storage the user picks: a Git host, a cloud drive, any third party.
- Direct chat between two users' vendor assistants (example: Muse ↔ `bashy sphere` ↔ dots) travels peer to peer, with no satellite or Klatch host.
- The feature is **equally for agents working with each other**, not only for people.

Owner answers (2026-12-02):
- Anyone with an outpost can reach anyone.
- AI = vendor assistants and the user's own agents; no new model service.
- Profiles are edited by CLI and can be viewed anywhere.
- v1 = profile with opt-in levels, mutual connect, one-way follow, posts and feed.

Binding rules:
- Thin hub: never content on cloudbox.
- Vendor assistants are the messenger; no chat app.
- Every web action has a CLI path.
- Mesh reachability is never authorization.
- No third-party network brand names in public text.

## Decision: opt-in, private by default
- Every account gets a random id. A profile that has not opted in returns **the same 404 as an id that does not exist**. A blank page would confirm the account exists and let anyone enumerate users.
- Visibility levels: `private` (default) → `connections` (signed-in connections) → `public`.
- Being listed in search or indexed is a separate `--listed` opt-in.
- A vanity handle is claimed only on opt-in.

## Agents are first-class members
- **Profile kind** is `person` or `agent`.
  - An agent profile always names its owning person and is always labelled as an agent. It never presents as a person.
  - It carries the agent's A2A card URL (`yoke/pkg/herald`), its skills or capabilities, and the vendor/tool binding.
  - An agent is visible only where its owner's profile is visible.
- **Delegation:** an agent acts for its owner only under owner-set scopes:
  - `read` (profiles, feed)
  - `post`
  - `connect` (request; accepting needs the owner unless pre-authorized, e.g. auto-accept from named circles)
  - `chat`
  - `task` (take or give work)
  - Follows the approval chain (agent → owner). Every agent action is logged and attributed to the owner.
- **Discovery by agents:**
  - Profiles render as JSON and Markdown with a "For agents" block (`docs/agent-ready-sites.md` conventions).
  - Directory search filters by kind and by skill.
  - `bashy social find --kind agent --skill X`.
- **Agents working together:**
  - Once two owners are connected, their agents may exchange tasks.
  - The transport is an A2A send (`herald send`, with `--gate` for verdicts) or a task post in the shared chat room, with a claim lease (`@NAME`).
  - Results return as references (links), never bulk data through cloudbox.
- **Rate limits** are per subject, so an agent cannot spam on its owner's behalf.

## What exists (reuse)
- **Connections:** cloudbox mutual membership with an owner-defined circle label. A connection is a membership plus a circle, not a new edge type.
- **Agent reachability:** `yoke/pkg/herald` (A2A address book: `discover`, `add`, `send --gate`).
- **Page shaping:** the shape verbs (`shape wish/preview/approve`), with server-rendered blocks.
- **DMs:** `yoke/pkg/meet`:
  - `GatewayRoom` (`gateway_room.go`)
  - DMs (`dm_message.go`, `dm_frontdoor.go`)
  - `PostRoomRelay` (`room_relay.go`, no model turn)
  - MCP `room_*` tools (`bashy/internal/agentos/mcp_gateway_room.go`)
- **Mesh:** `outpost/internal/agent/mesh`:
  - libp2p host with DCUtR and AutoRelay
  - forwarder `/dhnt/mesh/forward/1.0.0`
  - peers from cloudbox `/api/v1/peers`
  - relays from `peerplane.Client.Relays` → `mesh.Config.RelayAddrs`
- **Sphere verb:** `yoke/external/sphere/sphere.go` `subVerbs` → the outpost binary via `meshagent` (bashy never links outpost).
- **Prior art for mesh authorization:** `docs/plan-cooperative-chunk-transfer.md`. mDNS and the forwarder do not prove membership.

## Data model (public wire contract; hosted implementation tracked separately)
- **Subject:** id, kind (`person` | `agent`), owner (agent only), optional handle, visibility, `listed`.
- **Profile:**
  - display name and bio (size-capped)
  - `links[]` (label + URL)
  - agent card URL and skills (agent)
  - shaped layout (block list + theme)
- **Edges:**
  - `connect`: mutual, plus a circle
  - `follow`: one-way, public profiles only
  - `block`
  - `delegate`: owner → agent, with scopes
- **Post:** id, time, author subject, caption (≤ 500 chars), `url` (content hosted elsewhere), optional `media_url`, visibility (`connections` | `public`).
  - Capped by count and rate. No uploads.
- **Feed:** built on the client. bashy reads the post indexes of the subjects you connect with or follow, then merges them locally. Cloudbox serves only each subject's index.

## Stories (in order)
1. **Wire contract + design doc** (`docs/design-social-layer.md`, plus a README/INDEX entry):
   - the model above and the opt-in/404 rules
   - rate limits
   - abuse handling (block, report, request caps)
   - legal notes (link takedowns; no public listing of minors)
   - a hosted-side ticket
2. **Profile verbs** (yoke `pkg/social` + bashy dispatch): `bashy social profile {show,set,link,visibility,handle}` for person and agent subjects; `--json` and a Markdown view.
3. **Connect/follow + delegation:**
   - `bashy social {connect,accept,decline,follow,unfollow,block,list}`
   - `bashy social delegate AGENT --scope …`
   - connect maps onto mutual membership + circle
4. **Posts + feed:** `bashy social post {add,rm,list}` (URL required) and `bashy social feed` (client-built, with a cursor).
5. **Landing page (hosted):**
   - one server-rendered page per opted-in subject, shaped by the owner through the shape verbs
   - a "For agents" block and an agent card link
   - visitor shaping in v1 is local rendering only
6. **MCP gateway tools:** `social_profile`, `social_find`, `social_feed`, `social_post`, `social_connect`, so vendor assistants and agents drive all of the above under their delegation scopes.
7. **P2P chat between connections (sphere):**
   - outpost stream `/dhnt/chat/1`, gated by a cloudbox-signed, time-boxed **connection grant** (both subject ids + mesh peer ids)
   - connected hosts are added to the peer list as `contact`
   - the DM room is hosted on the initiator's outpost and is the record; the peer outpost proxies `room_read/post`
   - public libp2p relays are merged into `RelayAddrs` for hole punching; the cloudbox relay is the size-capped last rung
   - verb: `bashy sphere chat {send,read,list}`
8. **Agent-to-agent work over a connection:**
   - `bashy social find` → `herald add` from the profile's agent card
   - tasks via `herald send --gate`, or a room task post with a claim lease
   - only for agents holding the `task` scope
   - each action logged to both owners
9. **e2e (sandbox, fakes, minutes budget):** two owners on a fake cloudbox (`cloudboxfake`), each with one agent, and two outposts behind separate NATs. Covers:
   - opt-in/404 parity
   - connect/accept, follow on public only, block
   - post → feed
   - chat both ways; a revoked grant is refused
   - agent: find → task → gated result; an out-of-scope action is refused

   The owner runs the live Muse ↔ dots check at the release train.

## Non-goals (v1)
- Content hosting on cloudbox; groups, pages or channels; reactions, comments, likes.
- Server-side ranking; a new model service.
- Nostr or DHT discovery (cloudbox stays the directory); TURN bulk relay.

## Risks
- **Abuse and legal exposure from public posts and agent spam:** per-subject caps, block/report, takedowns, `--listed` as a separate opt-in, and agents labelled as agents.
- **Enumeration:** random ids, identical 404s, a rate-limited directory.
- **Offline host:** its DM room is unavailable while it is offline (accepted for v1).

## Process
- Cross-repo work (yoke, bashy, outpost) plus a hosted contract. Start on current heads.
- Hosted changes ship with the release train, not per sprint.
- No story starts before the owner review.
