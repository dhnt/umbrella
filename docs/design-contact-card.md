# Contact card contract

An account's profile exposes contact details that its owner chooses to
share. The hosted side adds this profile next to the existing account
identity and membership; the profile endpoints below are new. People and agents looking up the same profile with the same identity
receive the same card. Owners edit their profiles through the CLI or MCP.
The hosted page and API are read surfaces for viewers. See the
[Sprint 777 execution plan](sprint-777-master-execution-plan.md).

## Profile fields

| Field | JSON type | Meaning |
| --- | --- | --- |
| `visibility` | string | `private`, `members`, or `public`. New profiles and existing profiles without a value default to `private`. Changing visibility preserves the stored cards. |
| `cards` | object | Up to one complete card per circle, plus an optional `public` card. An absent map is empty. |

The reserved map key `public` is the fallback audience. Other keys use the
existing membership circle syntax, a 1–32 character lowercase ASCII slug
matching `[a-z0-9-]+`. Membership reserves both `owner` and `public`.
Removing a key deletes its card. Each remaining card is a complete snapshot
of the details the owner chose for that audience.

| Card field | JSON type | Meaning |
| --- | --- | --- |
| `display_name` | string | Human-readable name. |
| `emails` | array of strings | Human email addresses. |
| `phones` | array of strings | Human phone numbers. |
| `links` | array of strings | URLs for human contact or reference. |
| `agents` | array of objects | Published agent roles and reach information. |
| `embed` | string | One optional URL per card for a feed, page, or video on storage the owner chooses. |

Each agent entry has a required `name` and `sphere_chat` boolean, and optional
`a2a_card_url` and `mcp_endpoint` strings. The name is a role address such as
`@steward` or `agent:research`. The role can keep its address when its backing
agent changes. The A2A URL points to that role's agent card, and the MCP URL
points to its endpoint. `sphere_chat` signals that chat is open to this role
for this audience. Each transport still enforces its own access rules.

Empty scalar fields and empty lists can be omitted. An omitted `embed` renders
zero embed blocks. A populated one renders one block using only the selected
card's URL. Link values are absolute HTTP or HTTPS URLs. Agent and embed URLs
are absolute HTTPS URLs. URL fields reject user information. The hosted
profile stores the URL and serves the reference. Embedded content is delivered
directly from its source to the viewer.

## Visibility and card selection

Resolve the viewer's relationship to the owner using the existing
authentication and active membership check. Use the circle the owner assigned
to that viewer, in the owner-to-viewer direction. Pending invitations and
revoked membership confer no circle access. A signed-in nonmember has the
same read access as an anonymous viewer.

| Visibility | Owner on a viewer route | Active member of this owner | Other viewer |
| --- | --- | --- | --- |
| `private` | Public card if present | 404 | 404 |
| `members` | Public card if present | Circle card, then public fallback | 404 |
| `public` | Public card if present | Circle card, then public fallback | Public card if present |

First apply the visibility gate. For an eligible member, return the exact
circle card if its key exists. If the viewer has no circle or that card is
absent, return the public card if present. If selection yields no card, return
404. An existing circle card with empty or omitted fields still wins. Selection
returns one whole card and never fills individual fields from another card.
Owners can inspect every stored card through the authenticated management read,
including when the viewer route yields 404.

For example, a member assigned to `family` receives that card's phone numbers
and agent routes. A `team` member receives only the team card when it exists,
or only the public card when the team card is absent. A private profile with
a populated public card remains owner-only.

## Public wire contract

Reuse the existing account identity, authentication, and membership protocols.
The profile's public identifier is opaque and randomly generated. The hosted
page is read-only at `/<id>` on the profile origin.

| Operation | Request | Successful response |
| --- | --- | --- |
| Read configuration | `GET /api/v1/profile` with owner authentication | `200` with `id`, `visibility` and the full `cards` map, plus an `ETag`. |
| Replace configuration | `PUT /api/v1/profile` with owner authentication, `If-Match` and a JSON object containing `visibility` and `cards` | `200` with the resulting configuration and its `ETag`. |
| Read a selected card | `GET /api/v1/profiles/{id}` or `GET /api/v1/profiles?email={email}` | `200` with `id` and `card` only. |

The email form is a single exact account lookup using the existing normalized
email identity. It applies the same privacy and selection rules as an ID
lookup. The selected-card response does not include the lookup email,
visibility, circle name, other cards, or links to those cards. An email
appears in a selected card only when the owner included it there.

Both selected-card lookups are rate limited per viewer and per client address,
and a limited request returns the standard `429` whether or not the profile
exists, so lookups cannot be used to list accounts or emails quickly.

A write validates the full configuration before replacing it atomically.
Use `428` for a missing `If-Match` and `412` for a stale version so concurrent
edits cannot silently overwrite one another. The client can read the latest
configuration and reapply its intended edit after a conflict.

### 404 parity

Within each read surface, an unknown profile, a profile hidden from this viewer,
and a profile with no eligible card return the same `404` response. Match the
body, content type, cache policy and any other externally visible headers with
the ordinary missing-profile response. There is no login redirect, empty
success page, partial card, or profile-specific metadata on these paths.
Apply this rule to both lookup forms and the hosted page, including HEAD if
served. On the API use the standard `not_found` error. Use
`Cache-Control: private, no-store` on viewer and management responses so that
a cached response cannot cross viewer identities or outlive a visibility or
membership change.

## Paired-machine write approval (Sprint 782 proposal)

Profile, contacts and sphere chat use the same account connection resolver.
By default it selects the pairing credential for the issuing hub.
The hub must accept an active pairing for the owner's `GET /api/v1/profile`,
the contact-sync reads (`GET /api/v1/members`, `GET /api/v1/members/of` and
selected-card lookups), and `POST /api/v1/peer/chat-ticket`.
Existing card-selection and chat eligibility rules still apply. Only the
profile `PUT` uses the separate `profile:write` grant and still requires `If-Match`.
See the [sphere chat ticket contract](design-sphere-chat.md#1-chat-ticket-the-hosted-delta).

The existing wire has no way to carry an owner approval the hub can verify.
The smallest addition is a request, owner decision and redemption on the
existing `POST /api/v1/tokens` route, with no new endpoint. On
`insufficient_scope`, the paired client opens or reuses one grant request
and returns pending with its `bashy approve` key. This approval has risk `access` and
must bypass delegation even when a delegate is allowed that risk. The owner
answers through `bashy approve` from an independently authenticated owner
session, or with an owner-only credential already authorized to mint
`profile:write`. That authentication stays outside the asking agent's reach.
Conductor review (2026-12-03), corrected after the hub side was written:
the gateway keeps no approval record on the hub. Its approvals live on the
machine that owns the work, and that is exactly where this request must not
be decided, since the asking machine would then decide its own request. So
the hub keeps this one record itself, and only the gateway's decision shape
is reused (approval id, digest, decision): the owner's signed-in assistant
session answers it with the existing `approve` tool, and the hub settles it
without creating a task. A pairing, a machine-bound token and a redeemed
grant can never decide.
The hub checks it on the decision submission and binds the decision to its
expiring request, owner, active pairing and exact `profile:write` scope.
A request key is safe to display and grants no authority. Pending stays
pending, and denial is final for that request, including on retry.

On retry, only the same active pairing can redeem the allowed request once
for an expiring token limited to `profile:write` on that owner's profile.
The hub returns the value only on redemption, with `Cache-Control: no-store`.
Write it directly to the `bashy secret` vault under an issuer-, owner- and
pairing-specific reference. Keep the value out of arguments, output, logs,
approval records and model context. Reuse it until expiry or revocation.
Renew by requesting a fresh owner decision. The owner can revoke with
`DELETE /api/v1/tokens/{id}`, and unpairing invalidates the
grant. If the hub rejects the grant as expired or revoked, clear the cached
value. Sandbox tests must cover the owner check, denial, redemption and
token leakage, plus profile read, contact sync and chat with only the pairing
credential.

Ordinary token minting only narrows the caller's scopes. A local approval
record, resume flag or agent signature provides no hub-authenticated owner
decision. Adding `profile:write` to pairing tokens would grant writes by
default. A chat ticket proves peer identity for chat only. Giving the asking
agent an owner credential would let it grant itself
access. Unfollow and whole-card removal are missing CLI verbs and remain
outside this mechanism.

## Size caps

Limits are inclusive. Count UTF-8 bytes after JSON decoding for individual
strings, array entries for list limits, and keys for the map limit.

| Item | Maximum |
| --- | --- |
| Cards per profile | 32, including the public card |
| Audience key | 32 bytes |
| Display name | 128 bytes |
| Emails | 8 per card, 254 bytes each |
| Phones | 8 per card, 64 bytes each |
| Links | 16 per card, 2,048 bytes each |
| Agents | 16 per card, 128 bytes per role name |
| A2A card URL and MCP endpoint | 2,048 bytes each |
| Embed URL | One per card, 2,048 bytes |
| Decoded request body for the configuration write | 128 KiB before JSON parsing |

Both the per-field and whole-body limits apply. The hosted API rejects an
oversized body with `413`, malformed JSON or a wrong JSON type with `400`, and
invalid field values or counts with `422`. A rejected write preserves the
previous configuration. These profile fields accept text and URL references
only. There is no upload.

## Hosted ticket for Sprint 777 Story 4

[Story #3484](todo/61b57b4defb6-hosted-profile-page-entitled-card-one-embed-block.md)
implements the contact-card profile delta. Add the bounded fields and API
operations above next to the existing account identity and membership. Reuse the hosted front door
on the dedicated profile origin. Render the selected card's human details,
a “For agents” block containing its advertised agent routes, and its optional
single external embed. The delivery scope is profile storage, selection,
read and write endpoints, and read-only rendering. Posts, feed storage,
content proxies, follow edges, directory search, handles, agent identities,
delegation, and chat belong outside this hosted change.

Acceptance checks for the hosted ticket

- An existing profile with no new fields defaults to private. Owner
  configuration reads and writes work with private visibility. A nonowner
  cannot manage a profile, and a stale write leaves the previous data intact.
- Test all visibility levels for the owner, members in distinct circles,
  signed-in nonmembers, and anonymous viewers. Check the exact-card match,
  public fallback, absent-card 404, empty-field isolation, and the next
  request after membership or visibility changes.
- Compare unknown, hidden, and no-eligible-card responses through both lookup
  forms and the hosted page. Verify status, body, relevant headers, and cache
  policy within each surface.
- Check each size boundary and a value just above it. Reject failed writes
  without storing any of their fields. Render zero or one embed blocks,
  using the selected card alone.
- Selected-card lookups past the rate limit return `429` for existing and
  unknown profiles alike.
