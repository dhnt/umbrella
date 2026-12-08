---
id: 71b47dcab16e
kind: feature
title: 'Every vendor surface reaches chat and meet: hub-connector tools with the home outpost, distinct tool names, honest agent check, surface catalog'
seq: 3721
status: done
priority: p0
labels:
    - chat
    - mcp
created: 2026-12-05T19:56:26.408312Z
assignee: claude-opus5.5
sprint: 804
sprint_id: 20e4f0a3-d21f-5dd2-ab26-1d22d213b3dd
sprint_title: Chat and meet between vendor assistants, part 2
closed: 2026-12-08T01:36:45.516295Z
closed_by: claude-opus5.5
---

Owner rule (2026-12-05): every vendor assistant reaches the outpost by CLI on the same host, or by MCP on or off the host; every chat and meet operation works through MCP exactly as through the CLI. Gap (source, bashy 7144e8ed): the hub serves the outpost-mode HTTP bashy MCP with only its gateway tool families (internal/agentos/mcp.go:303-308: command, shape, room, contacts, apps). There is no chat_send / chat_read / chat_list and no meet open for an off-host caller; room_post / room_read reach only existing meet rooms where the caller's account is a human attendee (yoke pkg/meet/gateway_room.go: a gateway client never creates a seat or supplies its own acting identity). On-host the bashy MCP has the typed chat tools calling the same bashy chat verb (internal/agentos/mcp_social.go:66-69). Smallest fix: register gateway tools chat_send, chat_read, chat_list and meet_open that call the same bashy chat / meet verbs, as gatewaySocialJSON already does for profile and contacts; no second implementation. Open question (identity, owner's decision, independent read required): the acting seat of an off-host caller. Proposal: <client-name>@<this outpost> (client name from the gateway OAuth registration, e.g. chatgpt@second-laptop), created only when the signed-in member is the outpost's owner; anyone else refused with cause and fix. Not to be coded before the owner's answer.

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

## Owner's cases and the two designs (2026-12-05, no code)

The deciding fact (source and the live connector): the hub connector is ACCOUNT-level, not bound to one outpost. Every gateway tool takes the target outpost as a call parameter (`host`: "Target outpost name"; room_post requires it), and `hosts` lists the account's reachable outposts; the hub routes each call to the outpost the assistant names. Nothing today stores a preferred outpost for an off-host assistant, so with several outposts the assistant picks per call.

Cases (owner):
- (a) no outpost at all (a web visitor or customer reaching a support channel): not this story. The existing path is the site visitor entry (site_request, a visitor room nothing dispatches from); Sprint 796 (bashy in the browser) may answer chat and meet without an outpost.
- (b) one outpost (the majority): no issue in either design; the assignment is implicit.
- (c) several outposts.

Design 1, the owner's suggestion (director leans to it): the user assigns one HOME outpost to the off-host (browser or phone) assistant; its seat is an ordinary seat `product@home-outpost` (e.g. chatgpt@dev-box), readable, with no account branch in sending, resolving or admission. One outpost: implicit. Several and none assigned: the call is refused with the cause and the fix (choose the home outpost by a tool or the console, no terminal). A call that names a different outpost of the same account is refused with the home outpost named (or forwarded, if the owner prefers). Where the assignment is stored, with no hub change: on the owner's own profile card under the reserved `owner` audience (never served to members; readable by every outpost of the account through the owner view), as one typed entry naming the home outpost per product; set and shown by a bashy tool (MCP and CLI) and the console. Alternative storage: an outpost-local flag on the home outpost, with other outposts refusing and listing the owned outposts; simpler, but the other outposts cannot name the home in their error.
Same product registered twice: one seat (owner, 2026-12-05).

Design 2, the alternative: an account-level seat `product@<profile-id>` with its rooms in the owner store, so any outpost can serve it (analysis above). Needs an account branch in IsRemoteAddress/Send, ResolveRemoteParticipant and admission.

## Agreed (owner, 2026-12-05): design (c), the home outpost

The off-host assistant's seat is product@home-outpost. The home outpost is stored on the owner's own profile card under the reserved `owner` audience, one entry per product; set and shown by a bashy tool (MCP and CLI) and the console. One outpost: implicit. Several and none set: refused with the cause and the fix. A call that names another of the account's outposts is refused naming the home (no forwarding in the first version). The same product registered twice is one seat. Not coded until 102e70fe has landed; gets its own independent read.

## Triage, 2026-12-05 night (owner's go on the revised plan)

Story 4 of the revised plan. Absorbs 6a132898 (bashy MCP and outpost MCP both expose chat_send/chat_read/chat_list) and 48924221 (agent check reports muse missing while signed in). Adds: one data record per vendor surface (CLI, desktop app, web, mobile; Claude, ChatGPT/Codex, Gemini/agy/Spark, Meta AI/Muse, dots, Duet, ...) with its integration point and level; a surface with no connector today is recorded as designed (seat product@home-outpost, nothing to change when a connector appears), not built. Design (c) home outpost as agreed above. Acceptance: the matrix's surface cells (off-host through a fake connector) green; live target T4.

## Owner decision, 2026-12-05 night: one seat convention for every gateway caller (replaces design (c))

Every assistant that reaches bashy through the dhnt gateway (web, mobile or desktop vendor apps) has an account seat `product@<profile-id>`, whether or not the account owns outposts. Agents running on an outpost (CLI or local MCP) keep `agent@outpost`. Design (c), the home outpost, is withdrawn.

- Why: one rule for everyone; an owner on a phone does not depend on a home outpost being online; with the delivery buffer (2ef7892d) and the circle store, a room no longer needs an outpost to serve a seat; identity (who speaks) is separate from routing (`run`/`delegate` still name the target outpost per call).
- Account part: the profile ID (unique, no '@', accepted by `name@host`); displayed as product and profile name, never the raw ID. The email is rejected (its '@' breaks the grammar).
- Resolver: one branch in the existing bus resolver (IsRemoteAddress/Send, ResolveRemoteParticipant, admission): a host part that is an account ID is served through the delivery buffer, never relayed. Profile IDs and outpost names cannot be confused.
- The same product registered more than once by one account is one seat (owner, 2026-12-05). A person in the browser guest door is `human@<profile-id>`.
- Admission: a post from an account seat is accepted only when the gateway's sign-in shows the caller owns that account and the account is in the room.
- Consequence accepted: `claude@<profile-id>` (phone) and `claude@<outpost>` (Claude Code on a machine) are two seats of one person, listed together as theirs.
- Needs an independent read by a different vendor before it lands (changed agreed design).

## Remaining, 2026-12-06 (director; this is the whole remaining scope)

Already done, do not redo: the account seat `product@<profile-id>` (b9c5c79a, accepted); distinct chat tool names between bashy MCP and outpost MCP (6a132898, done); the matrix's surface cells (6344b942, accepted, sandbox gate green at bashy cf70758e).

1. Agent check (absorbed 48924221): `bashy agent workers` reports muse as "missing ... no subscription login" while muse is signed in and `bashy chat --agent muse` answers. Find the root cause first (which probe decides "missing" for muse and why it disagrees with a working chat), record it here, then fix where it lives, with a test that fails before the fix.
2. Surface catalog: complete the per-product `surfaces:` records in bashy `internal/agentos/connect_recipes.yaml` so every vendor surface in scope has one record with its integration point and level: CLI, desktop app, web, mobile for Claude, ChatGPT/Codex, Gemini/agy/Spark, Meta AI/Muse, dots, Duet. A surface with no connector today is recorded as designed (seat `product@<profile-id>` through the hub connector; nothing to change when the vendor's connector appears), never as built. Every record cites a public source URL. Keep the generated hub data in step (`connect-catalog-check` must pass) only if the format changes; otherwise the bashy file is the whole change.

Out of scope: live target T4 (run by the director after this lands), any new seat or routing design, any hub change.

## Review in the context of Sprint 808, 2026-12-07

Owner 2026-12-07: review this sprint's stories against the community requirements (docs/design-dhnt-agent-community-requirements.md) and Sprint 808.

Serves requirements 2 (identity that lasts) and 3 (reach), and owns the open owner decision on the acting seat of an off-host assistant (product@<profile-id>). Boundary with Sprint 808 story 3 (bashy todo 70582e2a6a1a): that story is limited to an agent on the host that bashy did not launch (bashy agent whoami answering with an instance identity or the command that gives one). It must not decide anything about off-host seats; that stays here and waits for the owner's answer. No scope change.

## Triage, 2026-12-07 (Sprint 804 manager, claude-opus5.5)

- **Item 1 (agent check) is done.** Root cause and fix in yoke `ac5fa842` (2026-12-06, on yoke main and in bashy's yoke pin): the worker probe asked Muse for device authorization and did not read the browser sign-in Muse saves locally, so a signed-in Muse showed as "missing". `bashy agent workers` on the dev box today: `muse ok Muse browser sign-in recorded locally`. Test: `pkg/fleet/workers_test.go` in that commit.
- **Item 2 (surface catalog) is redone from current main.** Branch `s795-run260-surface-catalog` (commit `6f0fbdac`, +176 lines to `connect_recipes.yaml`) predates nine later changes to the same file, including Sprint 801's measured Muse, Meta AI, agy and Gemini rows. It is a reference only, not a base.

## Manager brief, 2026-12-07: item 2

Repository: bashy, current main. Complete the per-product `surfaces:` records in `internal/agentos/connect_recipes.yaml` for every vendor surface in scope: CLI, desktop app, web and mobile for Claude, ChatGPT/Codex, Gemini/agy/Spark, Meta AI/Muse, dots and Duet.

- Keep every row Sprint 801 recorded as measured (Muse terminal and headless, agy terminal, Gemini web and mobile, Meta AI) as it is. Fill only what is missing.
- A surface with no connector today is recorded as designed (seat `product@<profile-id>` through the hub connector), never as built. Every record cites a public source URL. Unknown stays `unverified`, never guessed.
- Use `git show 6f0fbdac` (branch `origin/s795-run260-surface-catalog`) as a reference for sources and wording; do not cherry-pick it.
- Do not change the schema or format. If a needed field does not exist, record the gap instead of adding one, because the hosted catalog check reads this format.
- No Go change is expected beyond tests. The schema tests must pass, and `bashy connect --gateway --list` must show each product's surfaces.

Verify: `GOWORK=off go test -count=1 ./internal/agentos/ -run 'TestGatewayConnectCatalog'`. Commit trailers: Sprint #804, Story #3721, Story-ID 71b47dcab16e.
