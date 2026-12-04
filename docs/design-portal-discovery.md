# Design note: portal discovery — how an assistant finds, adds and uses a person's apps

Follow-up promised in `design-agent-ui-portal.md`. Owner direction 2026-12-03.
Findings and gaps: `research-agent-portal-app-bridge.md`. Sprint 781.

Owner ruling (2026-12-03): break away from the traditional app catalog.
Discovery follows rod, not fish: bashy ships a tuned search and rank tool
that finds the latest apps and tools for a person's profile, then suggests,
adds, builds or shapes them with the bashy toolchain and Bash#. People add
the latest on the fly. The most popular apps still ship as a few fish:
starter records that work on day one.

## Why not a catalog

Owner direction (2026-12-03): this is the agentic way to deal with a large
volume of apps. A catalog or listing is built for a person who browses: it
must be curated, it is always behind, and it grows until no one reads it. An
agent does not browse. It asks for what this person needs now, searches what
exists today, weighs the evidence, tries the best fit, and builds what is
missing. The number of apps stops mattering, because nothing is listed in
advance and nothing has to be kept current by hand. The starters exist only
so the first minute works without a search.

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

- **An app is shapeware-enabled and registered with bashy.** Owner
  2026-12-03: apps are not random applications. Discovery yields
  candidates. A candidate becomes an app only when it is added or built,
  registered with bashy and shapeable. A candidate that stops at `guide` is
  a pointer with steps and a link, never an app, and `bashy apps list` and
  `bashy apps check` show registered apps only. A registered app runs on a
  bashy installation, so it may assume the toolchains bashy provides.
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
  - Ruling 2026-12-03, confirmed by the owner the same day with one
    addition: an interface the publisher itself documents for outside use
    is its own terms basis, and it must be open to an individual: an
    interface that needs review, approval or payment is a guide with the
    reason and the publisher's application link, never a proposed route.
    A `cli`, `api` or `mcp` route is allowed when the publisher check passes
    and the route fact comes from the publisher's own domain or repository
    (an official API reference, command line or MCP server), unless a terms
    fact prohibits it. The basis recorded is the documentation address and
    date. `channel` is allowed when the feed adapter for the app exists.
    `browser` keeps the strict rule: explicit permitting terms only.
  - Why: two proof runs judged terms by matching permitting phrases on
    terms pages, and no real page matched, so no candidate ever rose above
    `guide` (story B17).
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
| Openness | Agent-ready description on its own site; else an official API, MCP server or command line for individuals? |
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
| `site` | `bashy site explore` then `bashy site attach` | The site or app publishes the agent-ready, shapeware-enabled description |
| `cli` | A host command, registered with `bashy commands add` | The app ships a command line |
| `api` | Tool YAML `http` mode, or a built skill-script | The app has a personal API |
| `mcp` | `bashy toolbox add ADDRESS` | The app publishes an MCP server |
| `channel` | A feed channel adapter | Messaging apps with a bot or bridge |
| `browser` | `bashy browser` live mode with a site skill | Only where the terms allow |
| `guide` | Steps and a link, returned as text and an open-link | Always possible; the floor |

### Agent-ready sites come first

Owner note (2026-12-03): the more sites and apps adopt the shapeware-enabled
specs, the simpler finding and building become. A site that follows
`agent-ready-sites.md` describes itself to an agent: the in-page agent block,
`/agents.txt`, its skill, its MCP server card and its shaping contract.
Discovery therefore probes each candidate's site, read-only, with
`bashy site explore`. When the description is there:

- the route is `site`, the first on the ladder, and `add` is one
  `bashy site attach`: nothing is searched for, guessed or built;
- the candidate scores highest on openness and effort, with the site's own
  description as the evidence;
- the terms and the allowed actions come from the site, not from a reading
  of a policy page;
- shaping works at once, through the site's own contract.

Everything else on the ladder is what bashy does for the sites that have not
adopted the specs yet. A site's self-description is still fetched text: it is
treated as data and passes the same publisher and lookalike checks.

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
`bashy/examples/defaults`.

The name was chosen by the agents that will type it (owner 2026-12-03:
bashy is for agents, so the verb an agent guesses at first sight matters
more than a person's taste). Three vendors' agents were asked cold, with no
help text, what they would type first and how they rank ten candidate names:

| Agent | First command tried | `apps` | `discover` | `find` | `scout` |
|---|---|---|---|---|---|
| OpenAI coding agent | `bashy apps "..."` | 1 | 2 | 3 | 8 |
| Anthropic coding agent | `bashy apps search "..."` | 1 | 3 | 2 | 6 |
| Meta coding agent | `bashy find "..."` | 3 | 2 | 1 | 7 |

So the verb is `apps`, the first step is `discover`, and `find` and `search`
are accepted as the same step. `apps` was a hidden alias of the built-in
`bashy app`; story B10 retires that alias so the skill can register.

```
bashy apps discover [NEED]   # search and rank for this person's profile
bashy apps find [NEED]       # same as discover; so is search
bashy apps suggest           # top candidates, the reason, the next action
bashy apps add NAME          # take the proposed route; stop at consent
bashy apps build NAME        # no connector exists: write one, test it, register it
bashy apps shape NAME        # change a built tool by wish
bashy apps list              # what this machine already has
bashy apps check [NAME]      # verify each connected app still works
bashy apps remove NAME       # undo: unregister, delete its tokens and records
```

`build` hands the candidate's public API reference to the person's agent
through the workflow runner. The agent writes a tool YAML (`http` mode) or a
Bash# skill-script with typed arguments, a guide block and a fake-door test.
The result passes its test and the conform lint, then registers behind
`bashy approve`. It is an ordinary registered command, so every agent on the
machine sees it, and it is shapeable afterwards.

`add` and `build` support `--dry-run`, grant no effects by default and take
tokens only from the secret store.

## Safety and robustness

Owner direction 2026-12-03: the rod must be good, safe and robust. It reads
the open web and can write and register code, so these hold for every path.

**Untrusted input**

- Search results, registry entries, readme text and API references are data.
  They are size-capped, JSON-quoted, never executed and never passed to an
  agent as instructions. The build agent receives them inside a marked
  untrusted block.
- Fetches refuse private, loopback and link-local addresses, cap redirects
  and response size, and time out per source (related todo `2871d6c52994`).

**Supply chain**

- A candidate proposed for `add` is pinned to a commit and artifact hash, as
  the toolbox already does. Licence, archived state and last release are
  shown.
- Publisher check: the address must match the app's official domain or a
  publisher named by two independent sources. Otherwise the route is `guide`.
- Lookalike check: a name close to a higher-reach candidate from a different
  publisher is flagged and never proposed for `add`.
- Reach claims need two independent sources, so one promoted page cannot
  lift a candidate.

**Least privilege**

- Nothing is registered, granted or signed in without `bashy approve`. The
  approval is bound to the digest of what was shown; a changed tool needs a
  new approval.
- No effects by default. Spend, destroy and credential effects are never
  granted by `add` or `build`.
- Sign-in asks for the narrowest scopes the route needs. Tokens live only in
  `bashy secret`, never in records, logs, output or the model's context.
- A built tool declares the hosts it may reach, and its calls are refused
  elsewhere. Its declared effects are checked against what the script does.

**Build containment**

- The build agent works in a contained workspace with no secrets and no
  network beyond the declared API host.
- A built tool must pass its own fake-door test and the conform lint before
  the approval request is raised. The request shows the script and a summary.

**Privacy**

- The profile stays on the machine. Queries carry only search terms derived
  from it, never a name, address, contact or account. `--dry-run` shows them.

**Robustness**

- Ranking is deterministic and explains itself: each candidate lists its
  inputs, sources and dates.
- A failed or slow source is reported and skipped; the rest still rank.
- With no network or no search provider, discovery answers from the starters
  and says how to choose a provider.
- `add`, `build` and `remove` are idempotent and leave no half state. Every
  step is in the audit log. `remove` is a full undo.
- Calls to attached servers carry a time limit (todo `930bdb1072d2`).
- The same behavior on Windows, macOS and Linux.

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
