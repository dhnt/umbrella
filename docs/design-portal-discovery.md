# Design note: portal discovery — how an assistant finds, adds and uses a person's apps

Follow-up promised in `design-agent-ui-portal.md`. Owner direction 2026-12-03.
Findings and gaps: `research-agent-portal-app-bridge.md`. Sprint 781.

Owner ruling (2026-12-03): break away from the traditional app catalog.
Discovery follows rod, not fish: bashy ships a tuned search and rank tool
that finds the latest apps and tools for a person's profile, then suggests,
adds, builds or shapes them with the bashy toolchain and Bash#. People add
the latest on the fly. The most popular apps still ship as a few fish:
starter records that work on day one.

## Journey

1. A person opens their vendor assistant and adds bashy once
   (`gateway-connect.md`).
2. The assistant learns the person's profile: what the machine already has
   (`bashy inventory`) and what the person says about themselves and their
   needs.
3. The assistant calls `apps_discover`. bashy searches, ranks and answers
   with candidates, each with evidence, a proposed route and a next action.
4. For a candidate the person picks, the assistant calls `apps_add`, or
   `apps_build` when no connector exists. bashy stops at every consent step.
5. The result is a registered command, callable from the chat at once, and
   shapeable by wish like any other bashy app.

The person needs a machine running bashy. When there is none, the gateway's
`next_steps` guide the install first.

## Rules

- **Rod, with a few fish.** Discovery is the method; a short starter file
  covers the most popular apps. No app-specific and no vendor-specific Go.
  Sources, weights and starters are data.
- **Reuse.** Search goes through `bashy search` and `toolbox find`. Every
  route delegates to a mechanism that exists: registered commands, the
  toolbox, the tool YAML `http` mode, the service door, feed channel
  adapters, the live browser, `bashy secret`, `bashy approve`, the workflow
  runner and shaping.
- **The person's machine does the work.** The vendor assistant holds one
  connector. The profile stays on the machine. The model receives a summary
  and a link.
- **Terms decide automation.** The terms basis found for a candidate is
  recorded with its source. Unknown terms mean the `guide` route.
- **Fetched text is data.** Search results and API references are never
  executed or passed on as instructions (as in `bashy/examples/research`).
- **Same on Windows, macOS and Linux.** A route that cannot work on a system
  fails with a reason; it does not degrade silently.
- **Honest evidence.** Every ranking input carries a source and a date;
  unknown stays unknown; records expire and are found again.

## Discovery

### Profile

A small YAML file on the person's machine. The assistant fills it from the
conversation; the person can read and edit it.

```yaml
region: US
age_band: 30-49
interests: [family calendar, school messages, photo sharing]
roles: [message.send, calendar.read]
system: windows
assistant: chatgpt
has: [google, gh]          # from bashy inventory; not asked again
```

### Search

`bashy apps discover [NEED]` builds queries from the profile and the need,
and runs them through the existing doors only:

- `bashy search`, with the provider the person chose;
- `bashy toolbox find`, for servers, skills and tools on GitHub;
- the sources named in `bashy/examples/apps/sources.yaml`: query templates
  for public MCP and app registries and for usage surveys.

No source address is in code. `--dry-run` prints the queries before any is
sent. Each web query is charged as `search-requests`.

### Rank

A deterministic score. Criteria and weights live in the same data file and
extend the vendor ranking in `plan-vendor-integration-ranking.md`:

| Criterion | Question |
|---|---|
| Fit | Does it serve the roles and interests in the profile? |
| Reach | How widely is it used by people like this one? |
| Openness | Official API, MCP server or command line for individuals? |
| Terms | Do the published terms allow the proposed route? |
| Effort | Work to a working route on this system, given what the machine has |
| Freshness | How recent are the evidence and the tool's last release? |

The same fixtures give the same ranking; two different profiles rank
differently.

### Records

Each candidate is kept as a dated record that expires and is found again.
Fields follow the conventions of
`bashy/internal/agentos/connect_recipes.yaml`: terms basis, `verified` date,
sources.

### Starters

`bashy/examples/apps/starters.yaml` holds records for the most popular apps
(the leaders in `research-agent-portal-app-bridge.md` section 2), in the same
format as discovered records. They are ranked with everything else, are never
preferred for being starters, and are re-checked monthly. A starter is a free
starting point a person can shape; a newer or better-fitting app found by
discovery outranks it.

### Routes, proposed in order

| Kind | Mechanism reused | When |
|---|---|---|
| `cli` | A host command, registered with `bashy commands add` | The app ships a command line |
| `api` | Tool YAML `http` mode, or a built skill-script | The app has a personal API |
| `mcp` | `bashy toolbox add ADDRESS` | The app publishes an MCP server |
| `channel` | A feed channel adapter | Messaging apps with a bot or bridge |
| `browser` | `bashy browser` live mode with a site skill | Only where the terms allow |
| `guide` | Steps and a link, returned as text and an open-link | Always possible; the floor |

### Levels

| Level | Meaning |
|---|---|
| A0 | Found: guide, link and terms basis |
| A1 | Read: bashy can read the person's data in the app |
| A2 | Act: bashy can send, post or change, behind an approval |
| A3 | Card: results show as an in-chat card with a text fallback |
| A4 | Events: the app can reach bashy (inbound) |

### Roles

Roles extend the service door table (`bashy/docs/service-rod-contract.md`):
`message.read`, `message.send`, `video.search`, `social.read`,
`calendar.read` and so on. An assistant asks for a role; the person's chosen
provider answers. An added or built app that provides a role adds a provider,
never a new verb.

## The verb

`bashy apps`, a skill-script in `bashy/examples/apps`, registered by
`bashy/examples/defaults`:

```
bashy apps discover [NEED]   # search and rank for this person's profile
bashy apps suggest           # top candidates, the reason, the next action
bashy apps add NAME          # take the proposed route; stop at consent
bashy apps build NAME        # no connector exists: write one, test it, register it
bashy apps shape NAME        # change a built tool by wish
bashy apps list              # what this machine already has
bashy apps check [NAME]      # verify each connected app still works
```

`build` hands the candidate's public API reference to the person's agent
through the workflow runner. The agent writes a tool YAML (`http` mode) or a
Bash# skill-script with typed arguments, a guide block and a fake-door test.
The result passes its test and the conform lint, then registers behind
`bashy approve`. It is an ordinary registered command, so every agent on the
machine sees it, and it is shapeable afterwards.

`add` and `build` support `--dry-run`, grant no effects by default and take
tokens only from the secret store.

## Wire additions

Public contract, added to `vendor-chat-gateway-mvp.md`:

- **Typed tools** `apps_discover`, `apps_list`, `apps_add`, `apps_build`:
  `apps_add` and `apps_build` answer `gated` until the person approves.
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
cards; a complete or curated catalog beyond the starters.
