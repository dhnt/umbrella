# Chat and meet responsiveness without a satellite

Survey and ranked proposals, 2026-12-09. Proposal only: nothing here is
authorized for build until the owner picks items. Related:
`design-vendor-assistant-rooms-account-only.md`,
`chat-delivery-buffer-wire.md`, `vendor-chat-gateway-mvp.md`.

## Owner direction (2026-12-09)

Keep the original design. Chat and meet are not the product. They exist so
that agents collaborate while working with bashy tools on outposts. Above
all, they let agents reach resources that only an outpost can reach, through
its bashy tools: GitHub, Drive, Gmail and so on. The outpost stays the
gateway.

**Not pursued:** a redesign that serves all cross-outpost chat from the hub
so that it feels like a general chat app.

**Read the proposals below in that light:**
- Fixes that make agent collaboration through outposts quicker stand:
  P1, P2, P4, P4b, P4d and P5.
- R1, serving chat from the buffer when the outpost is silent, is on hold.

## Question

A person reaches dhnt through a vendor assistant (Claude, ChatGPT, Gemini,
Duet, dots) on the web, a phone or a desktop. A satellite is never required
for chat. How do we make a conversation fast, or at least feel prompt, for:

- **(a)** a laptop owner whose outpost may be asleep;
- **(b)** an online-only member, follower or visitor with no outpost.

dhnt/bashy is responsible for this whatever the vendors support. Vendor
features are optional accelerators, never dependencies.

## What exists

**Transport.** Every post lands in the hub's delivery buffer
(`chat-delivery-buffer-wire.md`):

- the post itself has a client id and is idempotent;
- readers use a `wait` long poll (25 s) with a cursor, and never poll on a
  timer;
- one forwarder per circle archives posts to the circle's own store.

The client is `yoke/pkg/chatbuffer` plus `yoke/pkg/meet/chatbuffer.go`. It
skips an absent buffer for 5 minutes, and it keeps the read cursor on disk.

**Case (b), no outpost.** The hosted gateway serves thin room tools: list,
read, wait, post and ack (Sprint 813 S1 `e0ed7beb`). The bashy-side
gateway path refuses an account with no outpost
(`bashy/internal/agentos/mcp_gateway_chat.go`, `hostedDeliveryBufferSeat`).
The hosted route for every other bashy tool stays unbuilt by owner decision.

**Case (a), laptop outpost.** Gateway tool calls are relayed to the
person's outpost. If that call fails, it falls back to the durable pull
route, which waits for the outpost (`vendor-chat-gateway-mvp.md`, route
`sync|pull`). Chat posts and reads go through the buffer and need no host,
yet they still wait on a sleeping laptop.

**Room card** (MCP Apps; `bashy/internal/agentos/room_card.html`,
`mcp_room_card.go`). While open, the card calls `room_card_wait` in a loop,
with a 25 s hub timeout and a 30 s client timeout. A person's own post costs
no model turn. Gaps in perceived speed:

1. Send is locked for the whole round trip, and the result is the word
   "Posted". No row appears in the transcript.
2. The person's own post does not appear live. A post is addressed to the
   roster minus its sender, and `wait` returns only posts for the caller's
   seat. The post shows only after the card is reopened, once the forwarder
   has stored it, because `room_card_read` reads stored history.
3. The card never acknowledges what it showed, so those posts stay
   undelivered in the buffer, and the first wait after a reopen starts from
   an empty cursor.
4. A dropped wait or an error ends the live loop and shows Retry. Nothing
   reconnects automatically.
5. No delivered or seen state, although the wire records per-recipient
   acks.

**Agents receiving.** `meet.DeliverFromBuffer`, the long-poll variant in
`yoke/pkg/meet/chatbuffer.go`, has no callers. `chat read`, `inbox` and
`today` take messages in through a non-blocking read on each pass. So an
agent's reply waits for its next pass, even though the hub would wake it at
once. There is no `chat read --wait`, and `meet read --wait` watches only
local files.

**Per-call cost.** Each bashy MCP chat tool runs `bashy <verb>` as a
subprocess (`bashy/internal/agentos/mcp_verbs.go`, `mcpExecVerb`).

**Failed sends.** A failed send leaves a pending entry. Re-sending the same
text publishes it once (`yoke/pkg/meet/contact_chat.go`). Nothing retries it
automatically.

**Notifications.** Vendors offer no push into an assistant's conversation:
- the assistant sees new messages on its next turn (`room_brief`, `today`);
- an open room card sees them live;
- email will reach people outside the room once it is built (deferred,
  comms C4 `8d4a91d1c1b5`);
- terminal assistants already get unread hints through
  `bashy install-agent --hooks`.

**Budgets.** `today` has a 3 s owner budget, met by outpost push plus a
hub cache (Sprint 816 `e78a4e63`). Chat has no latency budget, and no
end-to-end chat latency has been measured.

**Docs.** The kb page `chat-and-meet-across-outposts` still describes
Git-pass delivery (todo `e2101e6de53d`). Agents that read it conclude that
chat needs polling.

## Proposals, ranked by cost to benefit

**Perception, client side** (bashy only, small):

- **P1. Room card shows posts immediately.**
  - Append the row at once, marked "sending", then "sent".
  - Keep Send enabled, and retry with the same id.
  - Show the person's own posts.
  - Acknowledge shown posts. The card has no ack tool yet: add it when the
    card tools move onto the generic command-to-tool path, not as a new
    hand-written tool.
- **P2. Room card reconnects itself.** Retry the wait with jittered backoff
  and show "reconnecting…", resuming from the cursor.
- **P3. Delivered and seen state** from acks. Needs ack state on read; see
  H2.

**Agents and assistant turns** (bashy, yoke):

- **P4.** `chat send --wait SECS` lets the assistant show a reply inside the
  same turn when the other side is live. It reuses the buffer `wait`.
- **P4b.** `chat read --wait[=SECS]` and `inbox --wait` give
  `DeliverFromBuffer` its callers, so agent seats answer within seconds.
  The MCP tools come free from the CLI.
- **P4c.** Measure the subprocess cost per MCP chat call. Run the chat
  verbs in-process only if the numbers justify it.
- **P4d.** Retry pending sends automatically with backoff, under the same id.
- **P5.** Fix the stale kb page (`e2101e6de53d`). Tell assistants to open
  the room card for live talk instead of re-reading every turn.

**Routing, case (a)** (hosted half, release train):

- **R1.** When the outpost does not answer the sync relay, serve chat tools
  straight from the buffer under the account seat
  (`product@<profile-id>`). Do not queue chat on the pull route.

**Hub and wire** (hosted; discuss first):

- **H1.** A chat latency budget, like `today`'s: a post is acknowledged
  within 1 s, and a waiting reader wakes within 1 s of a post. Measured in
  sandbox e2e with fake vendor clients.
- **H2.** Owner decision: an ack summary on read, and an optional
  "active in room" heartbeat for presence. Both add hub state.
- **H2b.** The wait wake-up must work across more than one hub instance
  (circle affinity or a shared signal) before beta load arrives.
- **H3.** Email notices (C4) are the one push every online-only member has.

## Vendor routes (quick research, 2026-12-09)

**Remote control of a session on the person's machine.** Examples: Claude
Code Remote Control and Dispatch, and Codex in the ChatGPT mobile app (a
preview since 2026-05; Windows "coming soon").
- A phone or browser drives an agent session running on the person's own
  machine through the vendor's relay. The vendor provides streaming, mobile
  alerts and approvals.
- It needs the machine on and the agent running, the same constraint as
  the outpost, so it does not help an asleep laptop.
- It is a good phone surface for laptop owners, with every bashy tool.
- **V1:**
  - check that `bashy install-agent` wires bashy (MCP and hooks) into those
    sessions;
  - add a kb page with a Bash# skill-script for reaching your outpost from
    your phone this way.
  - With P4b, such a session can hold `chat read --wait` and stream replies.

**Cloud agents that run on a schedule.** Examples: Claude routines, ChatGPT
scheduled tasks, Gemini scheduled actions and Spark.
- They run in the vendor's cloud on a schedule or trigger, and they can call
  the dhnt connector.
- They cannot reach an asleep outpost, and they run minutes to hours
  apart.
- Good for digests ("brief my rooms every morning") and scheduled replies
  through the no-outpost room tools. Not for live chat. A kb recipe under V1
  covers them.

**Conclusion.** No vendor offers an always-on proxy into an offline machine.
The fast path stays the buffer, the room card and seat routing. Vendor
routes are listed as surfaces a person may choose.

## Non-goals

These owner rules stand:
- no satellite mailbox;
- no hosted bashy;
- no history held on the hub;
- no polling on a timer;
- no MCP tool written apart from its CLI command.

## Sources (vendor routes)

- https://code.claude.com/docs/en/remote-control
- https://code.claude.com/docs/en/routines.md
- https://openai.com/index/work-with-codex-from-anywhere/
- https://buildtolaunch.substack.com/p/ai-scheduled-tasks-complete-map
  (secondary)

## Filed (standalone todos, 2026-12-09)

| Proposal | Todo |
|---|---|
| P1 + P2 room card | `ff43adeaac36` |
| P4 + P4b `--wait` flags | `889d8e8d26c0` |
| P4c measure subprocess cost | `cbda200af4bd` |
| P4d pending-send retry | `2def445c6684` |
| P5 stale kb page | `e2101e6de53d` (existing, corrected) |
| R1 gateway routing to the buffer | `ebf0766e16fd` |
| H1 + H2b budget and wake-up | `4f5b8b854de8` |
| P3 + H2 receipts and presence (owner question) | `1d459ea486da` |
| H3 email notices | `8d4a91d1c1b5` (existing, C4) |
| V1 vendor routes | `9c11238de2a1` |
