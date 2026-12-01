# Research: agentic tool UIs as the advanced chat/messenger (2026-11-30)

The question is whether user M, working in Meta's Muse, can chat with user O, working in OpenAI's
dots, with cloudbox/bashy as the backing service.

The answer feeds Sprint 767 (docs/sprint-767-master-execution-plan.md), stories V6 and V8. Most
sources are secondary press and preprints. Everything here is checked live in V1 before it is relied on.

## Where the state of the art is (late 2026)

1. **No vendor ships cross-vendor, user-to-user messaging through its agent.** Vendor-native group
   chat is shrinking:
   - ChatGPT group chats were retired from 2026-07-09.
   - Consumer Copilot group chats were retired from 2026-08-18.

   Multiplayer AI has moved to where the people already are:
   - Claude Tag lives in Slack (beta since 2026-08-03).
   - dots take messages in ChatGPT, Slack and Teams, and texting is in a limited beta.
   - Meta AI can be tagged in WhatsApp and Messenger groups.
   - Muse has a WhatsApp connector.
   - Poe groups hold up to 200 people.

   In every case it is one vendor's agent joining one platform's human chat. Nothing gives a neutral
   room that agents from different vendors share.
2. **The always-on agents are inboxes, not messengers.** People message *their own* dot or Muse. No
   source shows either one messaging a third party on the user's behalf. Muse asks before it sends
   email or spends money.
3. **The protocols are split by role:**
   - **MCP** is agent-to-tool. Every vendor UI is a client.
   - **A2A** v1 is agent-to-agent, now under the Agentic AI Foundation (Linux Foundation). Adoption is
     enterprise first (Microsoft Agent Framework and others), with no consumer messenger.
   - NEAR's AITP is a smaller alternative for agents crossing trust boundaries.
4. **MCP has no arbitrary push.** The 2026-07-28 revision keeps a single opt-in `subscriptions/listen`
   stream, for list changes and *resource subscriptions*. Progress and messages travel only on the
   stream of the request they belong to, and a server cannot message a client whenever it likes.
   There are two workable ways to deliver new messages:
   - **resource subscriptions**: a room is a resource, and the server sends `updated` on it;
   - **an always-on agent that polls**: dots and Muse keep working between chats, so they can call
     a `room_brief` on a schedule.

   People are still notified through ordinary channels (phone push, messengers).
5. **Messenger bridging already exists.** Beeper Desktop ships an official, local, experimental MCP
   server over its Matrix bridges (WhatsApp, Slack, Signal, Discord, and so on). In our stack:
   - `yoke/pkg/feed` already has Matrix, Telegram, Slack and Discord adapters;
   - tuwunel is the self-hosted Matrix server;
   - Klatch is our messenger.
6. **Agent-to-agent between two users' agents is an open safety problem.** All of these are 2026
   preprints:
   - CalBench: scheduling between agents with private calendars.
   - SovereignNegotiation-Bench: one personal agent bargaining with another. Policies that optimize
     for agreement fail more often on privacy and consent.
   - ConVerse: privacy risk compounds over turns of agent-to-agent dialogue.
   - AgentSocialBench: prompting alone does not keep agents in a social network private.

   The common lesson: disclosure limits and consent gates belong outside the model.

## What this means for M (Muse) and O (dots)

The gap is a **neutral, owned room that each vendor's agent reaches as a tool**. Cloudbox/bashy
already has the parts:
- `bashy meet` rooms, including DMs;
- `@NAME` addressing;
- circle and relationship identity;
- the Sprint 646 gateway;
- the one agent model, where the agent carries its member's identity.

```
M ── Muse ──MCP──┐                         ┌──MCP── dots ── O
                 ├─ cloudbox gateway ── room on the hosting outpost (transcript, audience)
 Klatch / WhatsApp / ntfy  ◀── notify ──────┘   (people who are not in a vendor UI)
```

The flow:

1. M says "ask O if Friday lunch works."
2. Muse calls `room_post(dm:O, text, @O)`. The post carries M's identity and the tag `via muse`.
3. The room on the hosting outpost appends the message.
4. O is told on their own channel (ntfy, Klatch, or a messenger feed adapter).
5. O's always-on dot calls `room_brief` on a schedule, or because O asks "anything new?".
6. The dot drafts a reply.
7. O approves the reply, or O's policy lets it through.
8. The dot calls `room_post`.

Both people keep their own agent. Neither vendor has to support the other.

There are three modes, each with its own consent level:

| Mode | Who writes | Gate |
|---|---|---|
| Relay | The person writes; the agent carries the words | None beyond membership |
| Draft | The agent drafts; the person approves before posting | One approval per post |
| Delegate | Agent talks to agent, for example to settle a time | Disclosure policy plus approval before any commitment; full transcript visible to both people |

These map onto the existing autopilot levels `observe`, `approve` and `auto`.

## Recommendations for Sprint 767

- **V6, additions:**
  - Model rooms and DMs as MCP resources (`room://…`), so clients that support resource
    subscriptions get `updated`. Everything else uses `room_brief`.
  - Mark each post as written by the person, drafted by the agent, or delegated.
  - Give each member a posting level (relay, draft or delegate), reusing the autopilot levels.
  - Notify people who are not in a vendor UI through the existing notify and feed channels.
- **V8, addition:** a DM scenario. Member M on fake client "muse" and member O on fake client "dots"
  exchange relay and draft messages. The draft waits for O's approval. A delegate exchange stops at
  the commitment gate.
- **One spike, not built yet:** a disclosure policy for delegate mode, covering what an agent may
  reveal about its member (calendar, contacts, files), kept outside the model and enforced at the
  gateway. The design is checked against the benchmarks above.
- **Not now:**
  - A2A between vendor agents. No consumer vendor agent exposes it yet; herald covers it as data
    when one does.
  - Beeper, used as an optional channel adapter later.

## Sources

- Linux Foundation / Agentic AI Foundation A2A: https://en.wikipedia.org/wiki/Agent2Agent
- A2A v1 in Microsoft Agent Framework: https://devblogs.microsoft.com/agent-framework/a2a-v1-is-here-cross-platform-agent-communication-in-microsoft-agent-framework-for-net/
- ChatGPT group chats retired: https://usepoly.co/chatgpt-group-chats
- Multiplayer AI compared: https://kylon.io/blog/multiplayer-ai-agents-compared
- dots vs Muse channels: https://www.mindstudio.ai/blog/openai-dots-vs-meta-muse, https://www.tryagentsonic.com/articles/openai-dots-whatsapp, https://openaimaster.com/muse-ai-meta-guide/
- MCP 2026-07-28 spec: https://blog.modelcontextprotocol.io/posts/2026-07-28/, https://modelcontextprotocol.io/specification/2026-07-28/changelog, https://docs.mcp-use.com/v2/typescript/server/notifications
- Beeper Desktop API and MCP: https://www.beeper.com/desktop-api
- CalBench: https://arxiv.org/abs/2605.09823; SovereignNegotiation-Bench: https://arxiv.org/pdf/2607.02814; ConVerse: https://arxiv.org/html/2511.05359v1; AgentSocialBench: https://arxiv.org/html/2604.01487v1
