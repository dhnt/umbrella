# Sphere chat: direct messages between members' outposts

Sprint 777, story 6 (`4b231e75775c`). Status: design, conductor-approved to build.
Builds on the contact card contract (`design-contact-card.md`) and on Sprint 776
(always-on steward, role-keyed private chat, genie front with a daily cap).

## Goal
Two owners who are active members of each other's circles can message each
other, and each other's steward, directly between their outposts over the
sphere mesh, with no satellite and no chat service in the middle.

## What exists, and the gap
- The mesh has one stream protocol today, the service forwarder. An inbound
  stream is admitted by service name only; the remote peer is not checked.
- Each outpost already pulls its owner's active, mutual members (with circle)
  every 30 seconds. That copy is relationship data only and proves nothing
  about who is on the other end of a stream.
- The cloud plane already signs short-lived Ed25519 tickets that outposts
  verify offline (with the public key they receive at pairing), with a replay
  cache. Today those tickets cover one other use only.

The gap is identity on the stream: binding "this libp2p peer" to "this member".

## Decision
### 1. Chat ticket (the hosted delta)
`POST /api/v1/peer/chat-ticket` with body `{"to": "<email or profile id>"}`,
called by the sender's outpost with its paired host credential.

The cloud plane answers only if the target owner lists the caller's owner as an
active member (the same fact the receiving outpost rechecks in its member
copy). Otherwise it returns the same 404 as an unknown target, so the endpoint
cannot be used to learn who exists or who is connected.

Response:
```json
{"ticket": "<JWT>", "peer": {"peer_id": "<libp2p id>", "addrs": ["<multiaddr>", "..."]}}
```
- Ticket claims: `iss` = the cloud plane, `aud` = `chat:<recipient owner>`,
  `sub` = the sender owner's email, `peer_id` = the sending host's libp2p id,
  `iat`, `exp` (10 minutes), `jti`. Signed with the existing ticket key.
- `peer` is one online host of the recipient owner (v1: the most recently seen
  host that runs the steward); addresses include its relay circuit addresses.
  The cloud plane also queues the existing dial-back signal so hole punching
  works when the recipient is behind NAT.

No other hosted change: no message ever touches the cloud plane.

### 2. Stream protocol `/dhnt/chat/1` (outpost)
- Newline-delimited JSON frames.
- First frame from the opener: `{"ticket": "..."}`. The receiver checks:
  the signature with its paired ticket key, `aud` names its own owner, `exp`,
  `jti` not replayed, `peer_id` equals the stream's remote peer, and `sub` is
  an active member in its local member copy. Any failure: reset the stream,
  log the reason locally, answer nothing.
- Then message frames:
  `{"id": "<uuid>", "seq": <per-sender counter>, "from": "<sender email>",
  "to": "<role or owner>", "text": "...", "ts": "<RFC 3339>"}`
  and acks `{"ack": "<id>"}`. `to` is `steward` (the default, a role address
  from the card) or `owner`.
- Caps: 8 KiB per message, 64 frames per stream. The receiver rate-limits per
  contact: 30 messages per hour by default (configurable).

### 3. Per-side cache and outbox (owner ruling: an offline cache, not a record)
- Each outpost keeps one append-only log per contact
  (`<state dir>/sphere/chat/<contact slug>.jsonl`, mode 0600). Messages are
  deduplicated by `id`.
- Sending appends to the local log with status `queued` and to an outbox.
  The outbox drains when the mesh can reach the peer (on send, on the mesh's
  existing reconnect sweep, and when the peer list reports it online). A
  delivered message is marked `delivered` when its ack arrives.
- Reading is always local, so the owner and the owner's vendor assistant can
  read the conversation while the peer is offline.
- Delivery needs both outposts online at some point; store-and-forward is out
  of scope.

### 4. Inbound delivery to the steward (Sprint 776)
- An accepted inbound message is appended to the local log, then posted to
  the role-keyed private chat for that contact and role
  (`dm-<contact>-steward`, memory key `dm:<contact>:steward`), using the
  contact's email with a `sphere:` channel prefix as the human, the same way
  other external channels are represented.
- The steward answers through the genie front under the daily cap: the
  inbound message must reach the steward on the path the cap meters, not on
  the direct room-turn path that bypasses it. Over-cap messages queue as the
  cap already does, and the owner is notified.
- The steward discloses only what the contact's circle card allows: the brief
  for the turn carries that card as the disclosure limit. Its memory for the
  contact stays under the `dm:` key and is never merged into `role:steward`.
- Replies travel back the same way: the receiving outpost requests its own
  ticket for the sender and sends on a fresh stream; both sides' logs converge.
- `to: owner` messages are not answered by the steward; they notify the owner
  (bell) and wait in the log.

### 5. Verbs and tools
- `bashy sphere chat send CONTACT TEXT [--to steward|owner]`,
  `bashy sphere chat read CONTACT [--since ID] [--json]`,
  `bashy sphere chat list [--json]`. CONTACT is a contact-book name, profile
  id or email (resolved through `bashy contacts`).
- The verbs call the outpost daemon's local MCP tools `chat_send`,
  `chat_read` and `chat_list`, as the other sphere verbs do.

### 6. Relays
Hole punching uses the existing AutoRelay and DCUtR setup. Public libp2p
relays may be added to the static relay list; the cloud plane's own relay
stays the size-capped last resort. No TURN.

## Security notes
- Mesh reachability is never authorization: every chat stream carries a
  ticket bound to the remote peer id, and membership is rechecked against the
  local member copy, so a revoked member is refused within 30 seconds even
  with an unexpired ticket.
- No message content reaches the cloud plane; only the ticket request does.
- Text from a contact is untrusted input to the steward. It is wrapped as
  quoted external content in the turn, and it cannot change the steward's
  scopes or disclosure limit.

## Build order (one story, three commits in order)
1. Hosted: chat-ticket endpoint and the dial-back signal (private plane;
   merged to dev and verified on the gate host; ships with the release train).
2. Outpost: `/dhnt/chat/1` handler and verifier, per-contact log, outbox,
   rate limit, MCP tools; tested with a fake ticket signer and two in-process
   libp2p hosts.
3. yoke and bashy: `sphere chat` verbs; inbound delivery into the role-keyed
   steward chat through the metered path; tests with a fake outpost.

## Non-goals (v1)
Group chat, store-and-forward drop, message sync between one owner's several
hosts, attachments, end-to-end encryption beyond the libp2p transport
encryption, TURN.
