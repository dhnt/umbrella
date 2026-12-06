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
2. **The seat is `product@<profile-id>`.**
   - Design (c) of `71b47dca`, the home outpost, cannot apply: there is no
     outpost.
   - Use design 2's account seat for account-only members only. A person in
     the browser is `human@<profile-id>`.
   - The account branch design 2 lists (`IsRemoteAddress`,
     `ResolveRemoteParticipant`, admission) is needed only for these
     members.
   - Owners keep the home outpost.
3. **Messages go to the circle's store, never to the hub.**
   - Owner decision 2026-12-05 (option A, recorded on story `9e31b467`):
     a post from an account-only member travels through the gateway, and the
     hub's hosted runner writes the message file straight into the circle
     owner's Drive folder, whether or not any outpost of the owner is
     online. The hub stores no message body; it holds only the owner's
     revocable Google token, limited to the `drive.file` scope.
   - Why not through the owner's outpost: the outpost may be offline, a
     satellite is ruled out for chat, and the gateway's existing `pull`
     route would keep the body on the hub as a durable task.
   - `drive.file` shows the app only files written through the dhnt OAuth
     client, so the room folder is created by the app and every writer
     (hosted runner, each outpost's rclone remote) uses that client.
   - Rejected: an encrypted outbox on the hub (an exception to the no-body
     rule), members writing to Drive themselves as the only route (needs a
     Google account), a satellite mailbox.
   - Members with a Google account read the folder directly through named
     sharing; members without one read through the gateway.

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
   - The planned home is Sprint 796 (bashy in the browser), case (a) of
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
3. Account seat plus the gateway route that writes to the circle store,
   proved in sandbox e2e with a fake connector and a fake account.
4. Email invitation and email notification.
5. A room card using MCP Apps.
6. The browser guest door, within Sprint 796.

## Open decisions for the owner

- Account-only members get account seats `product@<profile-id>` while owners
  keep the home outpost: yes or no?
- Decided 2026-12-05: the hosted runner writes to the circle's Drive folder
  (option A, see item 3).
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
