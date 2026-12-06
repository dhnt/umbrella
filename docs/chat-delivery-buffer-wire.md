# Chat delivery buffer: public wire contract (Sprint 795)

Status: contract of record for Sprint 795 stories 2ef7892d (buffer),
178911fd (forwarder), b9c5c79a (account seat) and 63edc3dd (room card).
The hub implements it; bashy and outposts call it. Storage backend is the
hub's choice and swappable; nothing here depends on it.

All routes are under the hub's API base, behind the existing bearer or
gateway auth. The caller's identity (an outpost of a member, or a gateway
account seat) is taken from the credential, never from the body. A caller
only sees posts addressed to a seat it speaks for, in circles it belongs to.

## Post

`POST /api/v1/chat/circles/{circle}/posts`

Body: `{"room": "<room id>", "id": "<post id, client generated, unique>",
"from": "<seat>", "to": ["<seat>", ...], "body": "<text>", "envelope": {...}}`.
`envelope` is the sender's full room-store envelope (yoke pkg/meet
SharedEvent: id, room_id, topic, roster, from, to, kind, body, at, ...),
opaque to the hub and written to the store verbatim; outposts always send
it. The whole request is at most 8 KiB. A post created by the hub itself
(the hub's room page, or an account seat with no outpost) has no envelope;
the hub then writes a minimal one: `{"id", "room_id", "from", "to",
"kind": "message", "body", "at"}`, which outposts accept for a room they
already know.
`from` must be a seat the caller speaks for (`agent@outpost` of the caller's
outpost, `product@<profile-id>` for a gateway caller, `human@<profile-id>`
for the room card). Idempotent on `id`: a repeat returns the original
result. 201 `{"id": ..., "expires_at": "<RFC 3339>"}`. 413 over 8 KiB, 429
over the circle's rate (Retry-After), 403 not a member or seat not the
caller's. Errors: `{"code": ..., "error": ..., "fix": "<command or call>"}`.

## Wait

`GET /api/v1/chat/circles/{circle}/wait?seat=<seat>&after=<cursor>&timeout=25`

Long poll. Returns as soon as a post for that seat exists after the cursor,
or after the timeout with an empty list. 200 `{"posts": [...], "cursor":
"<opaque>"}`. Readers call it again with the returned cursor; they never
poll on a timer.

## Read

`GET /api/v1/chat/circles/{circle}/posts?seat=<seat>&after=<cursor>`

Same result shape as wait, without blocking. A post: `{"room", "id",
"from", "to", "body", "envelope", "at", "expires_at", "stored": bool}`
(`envelope` present when the sender supplied one).

## Acknowledge

`POST /api/v1/chat/circles/{circle}/posts/{id}/ack` with `{"seat": "<seat>"}`.
Idempotent. A post is deleted once every recipient acknowledged it and it is
stored in the circle's store, and never kept longer than 7 days (owner, 2026-12-05).

## Store link and deploy key (owner only)

`POST /api/v1/chat/circles/{circle}/store` with `{"kind": "git",
"address": "https://github.com/OWNER/REPO.git"}`: records the circle's store
on the hub. The hub generates a write deploy key for that repository and
returns `{"public_key": "ssh-ed25519 ...", "title": "bashy circle <circle>"}`;
the private half never leaves the hub. The owner's agent adds the public
key to the repository as a write deploy key (`gh repo deploy-key add
--allow-write`) and then calls `POST .../store/verify`, which makes the hub
push and delete a probe file. `DELETE .../store` revokes the hub's key.

## Delivery to the store

The hub writes each post once to the circle's repository at
`rooms/<room>/msg/<post id>.json` (the existing room-store layout): the
post's envelope verbatim, or the minimal envelope above, one writer per circle, pulling and retrying on
a rejected push. A post that expires before it is stored is reported to the
sender (on their next wait) and to the owner as a failure with the cause and
the fix. Outposts of the owner may still write the repository directly when
the hub is unreachable; the hub skips a post whose file already exists.

## Rooms and history (for callers with no outpost: the hub's room page)

`GET /api/v1/chat/circles/{circle}/rooms?seat=<seat>`: the rooms of the
circle the seat belongs to, read by the hub from the circle's store (the
forwarder's clone): `{"rooms": [{"room", "topic", "roster", "updated_at"}]}`.

`GET /api/v1/chat/circles/{circle}/rooms/{room}/history?seat=<seat>&before=<post id>&limit=50`:
stored posts of that room, newest first, as envelopes: `{"posts": [...],
"next": "<post id or empty>"}`. New posts still come from wait. Same
membership and seat rules as above. An outpost reads history from its own
room transcripts and does not call these.

## Notes from the hub implementation (2026-12-06)

- `{circle}` is one URL-escaped path segment `<owner profile id>/<circle
  name>`; a bare circle name is accepted only when it is unambiguous for the
  caller.
- Seats a credential may use: a paired outpost's credential only
  `agent@<that outpost>`; a signed-in browser session only
  `human@<own profile id>`; an assistant's connector (OAuth) credential only
  `<product>@<own profile id>`. A person posting from the room card inside a
  vendor assistant therefore posts on that assistant's seat (still no model
  turn) until hosts offer a trusted app-origin signal; the hub's own room
  page posts as `human@<profile id>`.
