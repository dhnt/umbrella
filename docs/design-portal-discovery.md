# Design note: portal discovery — how an assistant finds, adds and uses a person's apps

Follow-up promised in `design-agent-ui-portal.md`. Owner direction 2026-12-03.
Findings and gaps: `research-agent-portal-app-bridge.md`. Sprint 781.

## Journey

1. A person opens their vendor assistant and adds bashy once
   (`gateway-connect.md`).
2. The assistant asks which apps they use, or reads what the machine already
   has, and calls `apps_list`.
3. For each app the person names, the assistant calls `apps_add`. bashy takes
   the best route this machine supports, stops at every consent step, and
   answers with what is connected or with the steps and link to follow.
4. The connected app is callable from the chat at once.
5. To explore, the assistant calls `apps_find` with a need ("send a message",
   "read my calendar") and offers what the catalog has.

The person needs a machine running bashy. When there is none, the gateway's
`next_steps` guide the install first.

## Rules

- **Rod, not fish.** One data file and one verb. An app is data plus, at most,
  a small Bash# skill-script. No app-specific and no vendor-specific Go.
- **Reuse.** Every route delegates to a mechanism that exists: registered
  commands, the toolbox, the tool YAML `http` mode, the service door, feed
  channel adapters, the live browser, `bashy secret`, `bashy approve`.
- **The person's machine does the work.** The vendor assistant holds one
  connector. Data loads from the person's host; the model receives a summary
  and a link.
- **Terms decide automation.** An app is driven in the browser only where its
  terms allow, recorded with basis and sources, as in the vendor catalog.
  Otherwise the route is `guide`.
- **Same on Windows, macOS and Linux.** A route that cannot work on a system
  fails with a reason; it does not degrade silently.
- **Honest levels.** The catalog states what works for each app, with dated
  evidence, and is re-checked monthly.

## The app catalog

One YAML file, `bashy/examples/apps/apps.yaml`, with the conventions of
`bashy/internal/agentos/connect_recipes.yaml`.

```yaml
youtube:
  title: YouTube
  category: video
  link: https://www.youtube.com/
  roles: [video.search, video.list, video.upload]
  level: A1
  evidence: {verified: "live 2026-12-10", by: gate host}
  automation:
    ui: guide-only
    basis: one sentence on what the terms allow
    sources: [https://example.invalid/terms]
  routes:
    - kind: api
      command: google          # an existing registered command
      needs: [secret:google-oauth]
    - kind: guide
      steps: ["Open YouTube.", "..."]
```

### Routes, tried in order

| Kind | Mechanism reused | When |
|---|---|---|
| `cli` | A host command, registered with `bashy commands add` | The app ships a command line |
| `api` | Tool YAML `http` mode, or an existing skill-script | The app has a personal API |
| `mcp` | `bashy toolbox add ADDRESS` | The app publishes an MCP server |
| `channel` | A feed channel adapter | Messaging apps with a bot or bridge |
| `browser` | `bashy browser` live mode with a site skill | Only where `automation.ui` is `allowed` |
| `guide` | Steps and a link, returned as text and an open-link | Always present; the floor |

### Levels

| Level | Meaning |
|---|---|
| A0 | Cataloged: guide, link and terms basis |
| A1 | Read: bashy can read the person's data in the app |
| A2 | Act: bashy can send, post or change, behind an approval |
| A3 | Card: results show as an in-chat card with a text fallback |
| A4 | Events: the app can reach bashy (inbound) |

### Roles

Roles extend the service door table (`bashy/docs/service-rod-contract.md`):
`message.read`, `message.send`, `video.search`, `social.read`, `social.post`,
`calendar.read`, `notes.read` and so on. An assistant asks for a role; the
person's chosen provider answers. Adding an app that provides a role adds a
provider, never a new verb.

## The verb

`bashy apps`, a skill-script in `bashy/examples/apps`, registered by
`bashy/examples/defaults`:

```
bashy apps find QUERY     # search the catalog by name, category or role
bashy apps list           # apps this machine already has, and their level
bashy apps add NAME       # walk the routes; stop at consent; else the guide
bashy apps check [NAME]   # verify each connected app still works
```

`list` detects what exists without asking: installed commands, registered
commands and saved secrets. `add` supports `--dry-run`, grants no effects by
default and takes tokens only from the secret store.

## Wire additions

Public contract, added to `vendor-chat-gateway-mvp.md`:

- **Typed tools** `apps_find`, `apps_list`, `apps_add`: read-only except
  `apps_add`, which answers `gated` until the person approves.
- **Member-host tools**: the gateway routes `list_tools` and `run_tool` to the
  member's own machine under that machine's effect policy and audit. Anything
  registered there is callable from the chat without a change to the
  assistant's tool list. Listing each tool natively stays with todo
  `0fbc6e9efdf8`.
- **Guide**: `next_steps` names the apps tools on first contact; the kb is
  served as `kb_search` and `kb_show` (todo `c6e9e10f1067`).

## Sign-in

Many app servers need a browser sign-in. The toolbox gains one generic OAuth
flow for attached MCP servers: discovery, a loopback redirect in the person's
own browser, tokens kept in `bashy secret` and refreshed on use. Nothing is
stored at the gateway.

## Not in this design

Running apps for a person with no machine; marketplace listings; vendor
mobile apps; inbound webhooks (decision `cd9d0870e0a2`); per-app hand-built
cards.
