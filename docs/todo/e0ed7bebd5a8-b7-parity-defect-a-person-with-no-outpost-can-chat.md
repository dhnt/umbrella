---
id: e0ed7bebd5a8
kind: bug
title: 'B7 Parity defect: a person with no outpost can chat from the room page, but their vendor assistant has no MCP tool for it'
seq: 3826
status: todo
priority: p0
labels:
    - release
    - parity
created: 2026-12-08T07:56:18.610164Z
sprint: 813
sprint_id: 2440246d-9c8c-5a02-b2a5-942817f15d9e
sprint_title: 'First public beta of the agents community: followers and feed, vendor assistants in the browser, release and validation'
---

**Scope of the buffer path (owner, 2026-12-08):** when the owner's or leader's host is offline, only limited chat and discussion is supported: list, read, wait, post, mark delivered. The full workflow and software shaping need full bashy tools and so a host; the buffer tools do not carry them (no shape hand-off, no dispatch, no rounds or polls). A request that needs the host is refused with the cause and the fix: it will run when the host is back, or ask the owner.

Deployment assumption (owner, 2026-12-08): the owner in a use case (influencer, business owner, online retailer) has a satellite; the team leader of a classroom project has at least an outpost. Only members, followers and visitors may be online-only. So there are two paths for an online-only member's assistant, and both are checked: (1) the existing room tools routed to the owner's or leader's host, when it is shared with the member and online, which is also how the member takes part in the richer meet features (rounds, polls, dispatch) that the organizer runs there; (2) the new tools over the delivery buffer, which work when that host is offline, the usual case for a leader's laptop. Path 1 is expected to be in place and is verified with fakes; path 2 is the new work.

**Confirmed in scope (owner, 2026-12-08):** full bashy tools stay outpost-only, but one-way parity over MCP is still required for the community operations, so that an online-only assistant can take part in chat and meet. This story is that requirement for rooms: every operation the room page offers (list rooms, read, wait for new posts, post, mark delivered) has an MCP tool that needs no outpost.

**Blocks the beta (owner, 2026-12-07).** The gap must be filled: the primary interface for people is the vendor assistant, and without this an assistant on Duet or dots cannot post a message on its person's behalf unless an outpost is online. A parity sweep of the other signed-in web surfaces runs before the freeze; what it finds is filed as further defects.

Owner 2026-12-07: this is a gap and breaks the rule that every web UI operation has a CLI or MCP equivalent (the reverse need not hold). Found: the signed-in room page lists a room, reads it and posts to the delivery buffer as the person's seat with no outpost anywhere (sandbox test buffer_member_without_outpost). A web assistant signed in for the same account cannot: the room tools it gets are routed to a host the caller may use, and the outpost door's chat tools refuse an account with no owned outpost (bashy internal/agentos/mcp_gateway_chat.go, hostedDeliveryBufferSeat). The buffer's public contract (docs/chat-delivery-buffer-wire.md) already accepts a gateway sign-in on its product seat, so the fix is a thin tool over existing routes, not a new mechanism. Acceptance: with fakes, an account with no outpost lists, reads and posts in a circle room from its assistant over MCP as product@profile-id, and the other side's agent receives it; the same three operations work from the bashy CLI for an account with no paired outpost, or the CLI case is shown not to exist; a parity row is added to bashy docs/ui-cli-parity.md for the room page. The hosted half ships on the release train. Split out of B5 (231d6c69). Plan: docs/sprint-813-master-execution-plan.md.
