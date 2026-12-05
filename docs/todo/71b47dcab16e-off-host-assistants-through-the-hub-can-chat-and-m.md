---
id: 71b47dcab16e
kind: feature
title: 'Off-host assistants (through the hub) can chat and meet: gateway chat and meet tools'
seq: 3721
status: todo
priority: p0
labels:
    - chat
    - mcp
created: 2026-12-05T19:56:26.408312Z
sprint: 795
sprint_id: 5e960a5b-3a65-51be-be6f-12329464a109
sprint_title: Shape button to the director, shown on Riverside Bikes
---

Owner rule (2026-12-05): every vendor assistant reaches the outpost by CLI on the same host, or by MCP on or off the host; every chat and meet operation works through MCP exactly as through the CLI. Gap (source, bashy 7144e8ed): the hub serves the outpost-mode HTTP bashy MCP with only its gateway tool families (internal/agentos/mcp.go:303-308: command, shape, room, contacts, apps). There is no chat_send / chat_read / chat_list and no meet open for an off-host caller; room_post / room_read reach only existing meet rooms where the caller's account is a human attendee (yoke pkg/meet/gateway_room.go: a gateway client never creates a seat or supplies its own acting identity). On-host the bashy MCP has the typed chat tools calling the same bashy chat verb (internal/agentos/mcp_social.go:66-69). Smallest fix: register gateway tools chat_send, chat_read, chat_list and meet_open that call the same bashy chat / meet verbs, as gatewaySocialJSON already does for profile and contacts; no second implementation. Open question (identity, owner's decision, independent read required): the acting seat of an off-host caller. Proposal: <client-name>@<this outpost> (client name from the gateway OAuth registration, e.g. chatgpt@2ivy), created only when the signed-in member is the outpost's owner; anyone else refused with cause and fix. Not to be coded before the owner's answer.

## Revised seat principle (owner, 2026-12-05; uncoded until the owner agrees)

The off-host assistant's seat belongs to the owner's ACCOUNT, not to an outpost: an off-host assistant is connected to the account, and naming it after whichever outpost served the call would split one assistant into several seats (rooms and read cursors) and could collide with an on-host assistant of the same name.

Source check (yoke 228b8d6c + same-owner-chat 1ff386fe):
- Identifier for the host position: the account's PROFILE ID (social.Profile.ID; contacts book.ValidProfileID; already the identity of a contact chat seat and of the visitor room). It contains no '@' or '/', so `name@host` parsing (bus.SplitSeatAddress) accepts `chatgpt@<profile-id>`; it is unique across accounts, so two owners' ChatGPT seats never collide in a two-owner room. Rejected alternatives: the account email (principal URN `dhnt:agent/NAME@EMAIL` is the existing account form, but the email's own '@' breaks the seat grammar); a reserved word such as `owner` (the same string for every account, so two owners' seats collide in a shared room); a display handle (none exists on the profile).
- Rooms: the owner's own store (the `owner` card audience from 102e70fe), so any outpost of the owner can serve the assistant and all see one conversation; a single outpost with no store uses the local room directory.
- Two products are two seats by product name (the gateway's OAuth client name, e.g. chatgpt, claude). Two registrations of the same product for the same account: one seat by default (the same assistant); if both are live at once they get the existing main-line extension labels (chatgpt, chatgpt+2, bus.ParseExtensionLabel), keyed by the gateway's OAuth client ID (meet.RoomOAuthClient.ID).

What an account-level seat breaks in today's resolver, to handle in the fix:
- bus.IsRemoteAddress(`x@<profile-id>`) is true (host != PairedName), so Send would try the relay; it needs an account branch: host == this account's profile ID means "this account", served through the owner store, never relayed.
- ResolveRemoteParticipant / fleet.OwnedOutpost refuses it (not an outpost); same account branch.
- Admission (meet admitOwnedStoreSender) admits only owned outposts; an account seat is admitted only on the owner store and only from a post written by one of the owner's outposts on behalf of a gateway caller whose member is the owner.
- localSeatName/LocalSeatAddress never strip it (correct: it stays qualified on every outpost).
- Cursor files seen/<reader> map '@' to '_' (works; one cursor per account seat on each outpost).
