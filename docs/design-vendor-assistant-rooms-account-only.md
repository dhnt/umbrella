# Vendor assistants as the room UI, including members with no outpost

Design note, 2026-12-05. Status: research and proposal; nothing here is
authorized for implementation. Every item widens Sprint 795 (chat only) and
waits for the owner's go. Related: `design-agent-ui-portal.md`,
`vendor-chat-gateway-mvp.md`, `access-tiers.md`, `comms-strategy.md`,
`sprint-795-master-execution-plan.md`, story `71b47dcab16e`.

## Question

How can chat and meet be improved with the person's vendor assistant
(Claude, ChatGPT, Gemini, Meta AI/Muse, others) as the main UI and bashy as
the bridge, so that a person with no outpost takes part with only an email
address and a cloudbox sign-in?

## Short answer

Most of the pieces exist:
- the hub's OAuth MCP gateway;
- the `account` access level and its `hosted` route (Sprint 691 H3);
- design 2 of story `71b47dca`, an account-level seat `product@<profile-id>`.

A person with no outpost is missing four things:
1. **A seat.** No home outpost exists to name the seat after.
2. **Message storage.** The hub may not hold a message body (owner, 2026-12-04).
3. **Notifications.** MCP cannot push to a vendor assistant.
4. **A fallback.** Many assistants cannot add a custom connector.

The market leaves a gap open:
- ChatGPT has stopped creating new group chats.
- claude.ai never had group chat.
- Each vendor's sharing stays inside that vendor, usually inside one
  organization.

A room where every person brings their own vendor's assistant is
unclaimed.

## Findings

Sources marked "secondary" are blogs that contradict each other; verify them
against the vendors' help pages before building on them.

| Area | Finding | Meaning for bashy |
|---|---|---|
| MCP Apps (stable 2026-01-26, SEP-1865) | Sandboxed interactive HTML inside the chat. The app can call tools itself, and the host can push fresh tool results. Host support varies (an open rendering bug in one host). | A **room card**: transcript, a post box, join and approve buttons. While open, it polls the room through a tool call, so a live conversation costs no model turn per message. |
| MCP 2026-07-28 revision | Stateless core. Long work moves to the Tasks extension (`tasks/get`, `tasks/update`, `tasks/cancel`). Change notifications move to one `subscriptions/listen` stream. Multi round-trip requests (MRTR) replace server-initiated elicitation: the server answers "input required" and the client retries with the answer. No evidence found that ChatGPT or Claude open `subscriptions/listen`. | A meet round becomes a Task. Consent ("join this room?", "approve") is an MRTR input-required result. **No push to rely on:** a new message is noticed on the next turn, through the room card, or by email. |
| Connector availability (secondary) | Claude: Free allows one custom connector. ChatGPT: mostly paid plans with Developer Mode. Gemini app: custom MCP on the web for personal accounts, US, 18+. Consumer Meta AI/Muse: no documented custom MCP. | "Email plus sign-in" is not enough alone: many people also need an assistant that can add a connector. So a browser fallback is required, and listing in vendor directories removes the setup step. |
| Client registration (CIMD, SEP-991) | A client metadata document at a URL the client controls is the preferred registration; dynamic client registration is optional. | The CIMD URL is a stable key for the product name in the seat (`chatgpt`, not a random client id). Finishes Sprint 767 V4. |
| A2A v1 | Agent Cards are self-asserted. What the `auth-required` state means is left to implementers. | Not needed for a person's chat. At most, publish a seat as an Agent Card later. Cloudbox stays the identity authority. |
| Rooms with several people and agents (vendor posts, HUMA paper) | Common patterns: a shared space of people, agents and work; one agent answers per turn, and a mention wins; agents propose and people approve; most messages need no agent. | Matches meet (secretary, `route`, `adopt`). Add explicit floor control across outposts: a mention picks who answers, otherwise the room's director. Quick acknowledgements spend no model turn (owner ruling 2026-11-30). |

### Why ChatGPT retired group chats, and Claude never had them

- **OpenAI's stated reason.** Group chats were a pilot. Retiring them
  "keeps the product simpler" and lets OpenAI apply what it learned to
  experiences that serve more people; ChatGPT should still become more
  collaborative. Since 2026-07-09 nobody can create or join a new group
  chat, and existing history stays readable (read-only in the UK). OpenAI
  published no usage, cost or safety data.
- **Claude.** A claude.ai conversation belongs to one person, and sharing
  gives a view-only copy. Groups use shared Projects on Team and Enterprise
  plans, inside one organization, with chats private by default. Anthropic
  has given no reason.
- **Likely reasons (inference, not stated by either vendor):**
  - A group chat only helps when everyone uses the same vendor.
  - In a group, every reply is a paid model turn, and the model must decide
    when to speak.
  - Per-user memory, instructions and connectors do not mix safely in one
    shared context.
  - Both vendors are refocusing on collaboration inside an organization.

**Lessons for the bashy design:**
- Rooms work across vendors.
- Most messages spend no model turn.
- One agent speaks per turn.
- Each person's context stays with their own assistant; the room holds only
  what is posted.

## Proposed design for a member with no outpost

1. **Joining by email invitation.**
   - A member's assistant calls `room_invite <email>`, and the hub sends one
     invitation email.
   - The invitee signs in with their email. Accepting records the mutual
     membership.
   - The landing page offers "Add to Claude / ChatGPT / Gemini" (a directory
     or connector link to the gateway) and "Open in browser".
2. **One seat convention for every gateway caller (owner decision
   2026-12-05 night, story `71b47dca`).**
   - Every assistant reaching bashy through the dhnt gateway (web, mobile,
     desktop vendor apps) is `product@<profile-id>`, whether or not the
     account owns outposts; an owner on a phone is the same case. Agents
     running on an outpost keep `agent@outpost`. The home-outpost design
     (c) is withdrawn.
   - The profile ID is never shown; rooms display the product and the
     profile name. A person in the browser guest door is
     `human@<profile-id>`.
   - One branch in the existing bus resolver: an account ID as the host
     part is served through the delivery buffer, never relayed.
   - Who speaks (the seat) is separate from where work runs (`run` and
     `delegate` still name the target outpost per call).

3. **Messages go to the circle's store, never to the hub.**
   - Owner decisions 2026-12-05 night: **GitHub first with a hub
     forwarder, Drive second.**
   - GitHub (story `178911fd`): one private repository per circle under the
     owner's account. Members with a GitHub account are collaborators and
     push and pull directly. For members without one, the hub commits and
     pushes their posts and reads the repository for them, with a write
     deploy key on that one repository (no expiry, revoked by deleting it,
     no dhnt GitHub App). Only the owner needs a GitHub account. The hub
     sends each circle's writes one at a time and retries a rejected push
     after pulling.
   - Drive (story `9e31b467`), for owners without GitHub and circles that
     share files: the hub writes the message file straight into the owner's
     Drive folder with the owner's own Google Cloud project (the existing
     `bashy google` bring-your-own-project command over gws), limited to
     `drive.file`; every writer uses that one client so all see each
     other's files.
   - In both, the hub writes whether or not any outpost of the owner is
     online; message bodies wait only in the delivery buffer below. Why
     not through the owner's outpost: it may be offline, and a satellite is
     ruled out for chat.
   - The dhnt default store (one S3 bucket, a folder per circle, encrypted,
     story `6457c353`) stays the third store, for owners with neither GitHub
     nor Google.
   - Rejected: members writing to the store themselves as the only route, a satellite mailbox, a dhnt GitHub App or
     dhnt Google registration (a single registration the vendor could
     suspend).

   - **Delivery buffer (owner decision 2026-12-05 night, story
     `2ef7892d`).** Every post lands first in a hosted delivery buffer, a
     managed key-value table with built-in expiry. It holds a message only
     until every recipient has acknowledged it and it is written to the
     circle's store, and never longer than 24 hours. Readers are signalled
     and read from the buffer; one drain per circle writes it to GitHub or
     Drive through the forwarder, which also removes push races. A message
     that expires before it is stored fails loudly. This relaxes the
     2026-12-04 rule that the hub never holds a message body; the store
     still keeps the history. Estimated cost at 1,000 circles of five
     members and 100 messages a day: about USD 15 a month with signalled
     reads (polling every 30 seconds would add about USD 27).

4. **Notifications in three layers.**
   - **Pull:** `room_brief` on the next turn (exists).
   - **Card:** the room card polls while open.
   - **Email:** an email alert or digest with a link back to the room. Email
     is the one channel every account-only member has, so it is their
     default bell route.
   - Email is deferred today (comms C4, `8d4a91d1c1b5`), and replying by
     email is a separate decision.
5. **Browser guest door as the fallback.**
   - `bashy meet serve` already serves a room over HTTP and WebSocket. Put
     it behind cloudbox sign-in on the hub (a connection, not storage).
   - It serves people whose assistant cannot add a connector.
   - Backlog story `8fa5d4016b70`, case (a) of
     `71b47dca`.
6. **The same tool names everywhere.**
   - `chat_send`, `chat_read`, `chat_list`, `meet_open`, `room_post`,
     `room_read`, `room_brief`, `room_invite` behave the same on the CLI,
     local MCP and the hub connector.
   - This fills the gateway gap recorded in `71b47dca`.

## Suggested order (smallest first)

1. The hub accepts cards under the reserved `owner` audience (`91e747d6`).
   It already blocks Sprint 795.
2. Gateway chat and meet tools for owners (`71b47dca` as agreed).
3. Account seat plus the hub forwarder to the GitHub store (`178911fd`),
   proved in sandbox e2e with a fake connector and a fake account; the
   Drive store (`9e31b467`) after it.
4. Email invitation and email notification.
5. A room card using MCP Apps.
6. The browser guest door (backlog story `8fa5d4016b70`; Sprint 796 was closed as wontfix on 2026-12-06).

## Open decisions for the owner

- Decided 2026-12-05 night: every gateway caller has an account seat
  `product@<profile-id>`; agents on an outpost keep `agent@outpost` (item 2).
- Decided 2026-12-05: the hub writes for members without an account on the
  store; GitHub first with a deploy key, Drive second with the owner's own
  Google project (item 3).
- Email as the default notification route for account-only members; is
  replying by email in scope?

## Sources

- MCP Apps: https://blog.modelcontextprotocol.io/posts/2025-11-21-mcp-apps/ ·
  https://modelcontextprotocol.io/seps/1865-mcp-apps-interactive-user-interfaces-for-mcp ·
  https://github.com/modelcontextprotocol/ext-apps/blob/main/specification/2026-01-26/apps.mdx ·
  https://modelcontextprotocol.io/docs/extensions/apps ·
  https://github.com/modelcontextprotocol/ext-apps/issues/671
- MCP 2026-07-28: https://modelcontextprotocol.io/specification/2026-07-28/changelog ·
  https://tasks.extensions.modelcontextprotocol.io/specification/2026-07-28/tasks ·
  https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions.md ·
  https://modelcontextprotocol.io/seps/3415-events-extension
- CIMD: https://modelcontextprotocol.io/seps/991-enable-url-based-client-registration-using-oauth-c ·
  https://modelcontextprotocol.io/specification/latest/basic/authorization/client-registration ·
  https://workos.com/blog/client-id-metadata-documents-cimd-oauth-client-registration-mcp
- Group chats: https://help.openai.com/en/articles/12703475-retiring-group-chats-in-chatgpt ·
  https://support.claude.com/en/articles/9517075-what-are-projects ·
  https://usepoly.co/claude-group-chat ·
  https://www.cloudspress.com/openai-expanded-chatgpt-group-chats-to-all-users-then-began-retiring-them/ ·
  https://www.eesel.ai/blog/chatgpt-group-chat-review
- Connector availability (secondary): https://eseospace.com/blog/claude-vs-chatgpt-for-mcp/ ·
  https://www.usecarly.com/blog/chatgpt-mcp-servers/ · https://peliqan.io/blog/chatgpt-mcp/ ·
  https://www.usecarly.com/blog/gemini-mcp/ · https://docstash.ai/blog/gemini-custom-mcp-connectors ·
  https://www.aiagentslibrary.com/blog/meta-muse-mcp/
- A2A: https://blogs.agntcy.org/technical/identity/2026/08/25/agent-identity-tbac-a2a-task-authorization.html ·
  https://arxiv.org/pdf/2609.10871
- Rooms with several people and agents: https://posthog.com/newsletter/multiplayer-ai.md ·
  https://www.producthunt.com/posts/squidhub ·
  https://builder.aws.com/content/3GWa9vlB9hKRBJ5wYfo33DSbikZ/boardroom-designing-a-multiplayer-workspace-where-ai-agents-are-teammates-not-chatbots ·
  https://arxiv.org/html/2511.17315v1
