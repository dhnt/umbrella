# Sprint 819 master execution plan: introduce Bashy to the world, agents first

Sprint 819 · draft for owner review · 8 December 2026 · companion to [plan-bashy-discovery.md](plan-bashy-discovery.md)

## Goal

An agent given only "see dhnt.io" can find, install and connect the dhnt stack and say correctly what it is. A person who looks in their agent tool's store finds Bashy there and installs it in one step.

## Owner direction (2026-12-08)

- Before any advertising or public listing: the secure release, Sprint 820. Its plan and findings are kept in the private docs repository.
- No stories for new features. This sprint is checks, copy, tracking and submissions.
- Pitch: "Bashy: your tools, apps and team, the same in every AI assistant."
- Six agent tools and their siblings on desktop, mobile and browser: Claude, Codex, agy, Muse, OpenCode and ZCode (GLM). Other tools stay demoted. No editors.
- Keep track of the connector, plugin, add-on and MCP store of each, and apply or upload so that tool's users install Bashy easily.
- "See dhnt.io" covers the whole stack: sign-up, install and build for Bashy first, then outpost and satellite, and sign-up for the hosted hub.
- The hosted hub (cloudbox) stays private. It is the authentication and coordination point for every outpost and Bashy installation. A satellite always has an outpost attached, so it connects the same way.
- The agent is the screen (umbrella `CLAUDE.md`): agents discover first, store pages are the bridge.
- Each vendor assistant that installs Bashy adds a point to an invisible matrix, the Bashy ecosystem, in which agents and their owners collaborate through dhnt and outpost. Installing is the first step; connecting through outpost is what joins the matrix.

## Work items

| # | Item | What it does | Closes on |
|---|---|---|---|
| A | Front door check | From a clean profile, give each of the six agent tools only the bare link. It must install and connect Bashy, make a first call, say what Bashy is, and answer how to sign up, install outpost, join or provision a satellite, and build the open-source parts from source. Fix the copy that fails (site text, README, kb, connect recipes). | One transcript per agent tool |
| B | Store tracker and listing pack | Fill the store tracker below from each vendor's current documentation. Write one source for the listing copy (name, subtitle, description, first prompt, beta note). Prepare each store's package or metadata, the MCP Registry entry included. Bring the Sprint 772 hosted packages to the approved pitch. | Every tracker row has a store, a route and a status; each prepared package passes that store's own validation |
| C | Publication checklist | A release-train item: owner go per store, apply or upload, one real-account run after go-live, the listing URL, version and status written back to the tracker, and a dated todo for the thirty-day review. | Checklist filed and the go asked through the approval chain |

Story `e6bea593` (record the plan note) closes with the committed note.

## Store tracker

One row per agent tool and surface. Item B replaces every "to inventory" with the store's name, its submission route and a status. Status is one of: none exists, not eligible yet, prepared, applied, in review, listed (with URL and version). Item C keeps it current after the sprint.

Filled by story B (`de8633e97b3e`) on 2026-12-09 from each vendor's current documentation; every row cites the page read and the date read. Nothing below was submitted, uploaded or published: preparation only. Submission waits for story C, the owner's go per store, and acceptance of Sprint 820. Prepared packages and metadata live in `docs/listings/`; the one listing-copy source is `docs/listing-copy-source.md`.

| Agent tool | Surface | Store or directory | Submission route | Requirements (from vendor docs) | Status | Source read |
|---|---|---|---|---|---|---|
| Claude | terminal | Claude Code plugin marketplace (Anthropic directory via claude.ai) plus self-hosted marketplace option | Own marketplace: git repo with `.claude-plugin/marketplace.json`, users run `/plugin marketplace add` then `/plugin install`; or submit to Anthropic's directory from claude.ai on a paid plan | Working plugin with `.claude-plugin/plugin.json` (permanent kebab-case `name`, `displayName`, version discipline); `claude plugin validate --strict` passes; GitHub-hosted plugin for the directory route | prepared, not submitted (`docs/listings/claude-code/`) | [Publish and distribute a plugin](https://code.claude.com/docs/en/plugins/publish), read 2026-12-09 |
| Claude | desktop | Claude plugin directory (claude.ai/directory) — the desktop surface is served by the same directory and account sync, not a separate extension store | Submit new → Plugin bundle at claude.ai/directory/manage from a paid Claude plan; listing details are read from `plugin.json` and the README | Paid Claude plan to submit; public GitHub repository the submitter can push to; directory policy compliance (privacy policy, verified contact and support, tool annotations) | published 2026-12-11 (approved by Anthropic review) from `dhnt/claude-plugins` (main 6d22df5); auto-publish off; Claude GitHub app installed on dhnt with that one repository only | [Anthropic Software Directory Policy](https://support.claude.com/en/articles/13145358-anthropic-software-directory-policy), read 2026-12-09; [Publish and distribute a plugin](https://code.claude.com/docs/en/plugins/publish), read 2026-12-09 |
| Claude | browser and mobile | Claude connector directory (Sprint 772 package, renamed to the approved pitch) | Directory submission for a remote MCP connector (same portal family as the plugin directory) | Stable public HTTPS MCP endpoint; OAuth 2.0 for authenticated remote MCP; privacy policy, verified contact and support, sample-data test account, at least three working examples, annotated tools | prepared, not submitted (`docs/listings/claude-connector/`) | [Anthropic Software Directory Policy](https://support.claude.com/en/articles/13145358-anthropic-software-directory-policy), read 2026-12-09 |
| Codex | terminal and desktop | Universal plugin directory shared by ChatGPT and Codex (OpenAI) | Upload a plugin ZIP at platform.openai.com/plugins (Upload new or existing plugin → With MCP), resolve automated checks, submit for review, publish after approval | Verified individual or business identity; organization owner or Apps Management Write role; plugin package per the package guide (`plugin.json` at root, or `.codex-plugin/plugin.json`, plus `mcp.json`); for remote MCP, stable public HTTPS URL and authentication settings declared in the ZIP; reviewer access, five positive and three negative test cases and a video walkthrough for authenticated MCP | prepared, not submitted (`docs/listings/chatgpt-codex/`) | [Upload and submit your plugin](https://developers.openai.com/plugins/deploy/submission), read 2026-12-09; [Package your plugin](https://developers.openai.com/plugins/build/plugins), read 2026-12-09 |
| ChatGPT (Codex sibling) | browser, desktop and mobile | Universal plugin directory shared by ChatGPT and Codex (Sprint 772 package, renamed to the approved pitch) — same directory as the Codex row, one submission | Same ZIP upload route at platform.openai.com/plugins; one published plugin serves both ChatGPT and Codex | Same as the Codex row; hosted MCP changes are picked up automatically after publication, metadata or skill changes need a new ZIP | prepared, not submitted (`docs/listings/chatgpt-codex/`) | [Upload and submit your plugin](https://developers.openai.com/plugins/deploy/submission), read 2026-12-09 |
| agy | desktop and terminal | Antigravity Marketplace (`antigravity-plugins-official`, plus partner marketplace) | Curated marketplace listing (no self-serve public submission documented); local and GitHub install routes exist today: `agy plugin install` in the CLI, Customizations → Marketplace in the app | Plugin is a versioned pack (root `plugin.json` or `.antigravity-plugin/plugin.json`, `mcp_config.json`) that can bundle skills, MCP servers, agents, rules and hooks; marketplace inclusion is curated by Google | prepared, not submitted (`docs/listings/antigravity-agy/`); public submission route: none exists (curated) | [Plugins](https://antigravity.google/docs/plugins/), read 2026-12-09; [Marketplace](https://antigravity.google/docs/marketplace/), read 2026-12-09 |
| Gemini (agy sibling) | browser and mobile | Google Connected Apps Platform (Gemini app and Search) | Apply for the preview, then self-service onboarding in Google Connected Console (tool registration, review, publishing) | Remote MCP server built to the Connected Apps MCP guide; OAuth 2.1 for authorizing the Gemini app; preview admission is granted by Google in the application | not eligible yet — preview access not requested (`docs/listings/gemini-connected-apps/`) | [Connected Apps Platform](https://developers.google.com/connected-apps), read 2026-12-09 |
| Muse | terminal | None exists: Muse Code (terminal coding agent) has no public plugin marketplace; extension is by local MCP configuration. The directory route for the Muse product family is the Muse Connector Platform (next rows) | Local route (no submission): MCP server entry in `.config/muse/settings.json` (`mcpServers`), written by `bashy install-agent muse --mcp`. Directory route: see the Meta AI sibling row | Local: a working MCP server (stdio or Streamable HTTP). No store package applies to the terminal surface | none exists for a terminal store listing; local MCP metadata prepared (`docs/listings/muse-terminal/`) | [Muse Connector Platform](https://platform.muse.ai/), read 2026-12-09; Muse extension facts in `bashy/internal/agentos/connect_recipes.yaml` (`muse.reference`), read 2026-12-09 |
| Muse (Meta personal agent) | browser, desktop and mobile | Muse Connector Platform directory (platform.muse.ai) | Submit a connector at platform.muse.ai: describe the product, submit for review (functional, security and legal), appear in the Muse directory after approval | Hosted MCP endpoint over HTTPS (or a raw API), branding, policies and example prompts; business verification and a data-processing/security questionnaire; server control proved with a file under `/.well-known/`; reviewer test account | prepared, not submitted (`docs/listings/muse-connector/`) | [Muse Connector Platform](https://platform.muse.ai/), read 2026-12-09 |
| Meta AI (Muse sibling) | browser and mobile | Meta AI Connectors developer preview | Apply for early access on the Meta AI Connectors page; selected developers onboard through guided UI or MCP onboarding with OAuth account linking | Live REST API (or one in active development), a clear use case, work-email application; spots are limited and developers are selected in waves | not eligible yet — preview not open to self-serve submission; application not filed (owner's go required) (`docs/listings/meta-ai-connectors/`) | [Meta AI Connectors](https://dev.meta.ai/products/connectors), read 2026-12-09 |
| OpenCode | terminal and desktop | OpenCode ecosystem page (community listing) plus npm/GitHub plugin distribution; there is no review store | Ecosystem listing: submit a PR to the OpenCode docs ecosystem page. Distribution: publish the plugin as an npm package or GitHub repo that users add with `opencode plugin add` or the `plugins` array in `opencode.json` | A loadable OpenCode plugin package (npm name, GitHub repo or local directory under `.opencode/plugins/`); for ecosystem listing, a public project that fits the community list | prepared, not submitted (`docs/listings/opencode/`) | [Ecosystem](https://opencode.ai/docs/ecosystem/), read 2026-12-09; [Plugins](https://opencode.ai/docs/plugins/), read 2026-12-09 |
| ZCode | terminal and desktop | ZCode Plugin Marketplace (Public, Community and Personal segments) | Browse and install from Plugin Marketplace in the app (`Settings → Plugins` or the sidebar) or `zcode plugins install <plugin>@<marketplace>`; own catalogs can be added as a Personal marketplace — no public self-serve submission documented | A plugin directory bundling any of skills, commands, subagents, MCP servers and hooks, detected from its layout; a project must be open to use the marketplace | prepared, not submitted (`docs/listings/zcode/`); public submission route: none documented (marketplace is curated; Personal catalog route prepared) | [Plugin](https://zcode.z.ai/en/docs/plugin), read 2026-12-09 |
| All | any MCP client | Official MCP Registry (registry.modelcontextprotocol.io) | Write `server.json`, prove the namespace (DNS or HTTP challenge on dhnt.io, or GitHub), publish with `mcp-publisher publish`; the registry holds metadata only and other directories read from it. Name: `io.dhnt/bashy` (owner decision, 2026-12-08; DNS proof already done) | `server.json` with `name`, `description` (at most 100 characters) and `version`; a published package or remote endpoint the metadata points at, with the ownership proof the registry checks; registry is in preview | listed: `io.dhnt/bashy` 1.0.0-rc.51, active 2026-12-11 (Sprint 839; `docs/listings/mcp-registry/server.json`) | [Official MCP Registry](https://registry.modelcontextprotocol.io/), read 2026-12-09; registry publishing guidance in the plan's Registry name setup section, read 2026-12-08 |

## What "see dhnt.io" must answer

| Part | Sign up or join | Install | Build from source |
|---|---|---|---|
| Bashy (first and most important) | none needed | yes | yes |
| Outpost | pair once | yes | yes |
| Satellite | invite or provision | yes | yes |
| Hosted hub | sign up and sign in | nothing to install | not offered; it stays private |

Item A checks each cell with an agent and fixes the text where the agent cannot answer. It adds no page that people must read: the answers are data an agent reads from the site, the README and the kb.

## Order

A and B run in parallel now. Security work is in the dedicated Sprint 820 (secure release), which is a gate: no advertising, application or listing happens until it is accepted. C waits for Sprint 820 and for the release after Sprints 813, 814 and 815, because listings must point at that build.

## Rules for every item

- Existing paths only. `bashy install-agent` already connects all six agent tools; a failure is a defect to file (p0, onboarding), not new scope.
- Clean profiles on a test host, never the dev box's real configuration.
- Nothing is applied for, uploaded or published in A or B. Every submission is in C and needs the owner's go.
- Hosted page text changes ride the release train.
- All copy says "public beta" and makes no POSIX certification claim.
- Public text about the hosted hub describes what a person does with it and the public wire protocol, never its internals.

## Acceptance

1. Six transcripts: bare link to first successful call, each within five minutes.
2. Each agent tool's answer to "what is Bashy?" matches the pitch.
3. Each agent tool answers every cell of the stack table from the bare link.
4. The store tracker has no "to inventory" left.
5. Each prepared package passes its store's validation, and one copy source feeds them all.
6. Sprint 820 (secure release) is accepted.
7. The publication checklist is on the release train with the go requested.

## Non-goals

- Editor or IDE listings and integrations.
- New features, new demos or staged scenarios.
- Any submission before the release and the owner's go.
- Measuring adoption inside the sprint; it is the dated todo.

## Risks

- **Registry packaging.** The MCP Registry holds metadata and checks ownership through a published package. Bashy ships as one binary through an installer, so item B first finds the package form the registry accepts for it.
- **Stores change.** Several are previews. Item B reads each vendor's current documentation and records the date read.
- **A clean profile cannot always carry a sign-in.** Where it cannot, the run uses a scratch workspace on a signed-in test host.
- **The cross-assistant claim is proven on fakes only** until the real-account run in item C.

## Owner decisions (2026-12-08)

- The hosted hub stays private: sign-up only, no build, as in the stack table.
- ZCode (GLM) joins OpenCode on the list; the other tools stay demoted.
- The card's acceptance is replaced with the points above.
- Registry name: one MCP Registry entry, named under the dhnt.io domain and proved by one DNS record on it. The entry's repository field points at the GitHub repository, so the GitHub identity is carried without a second entry. A second entry under the GitHub account would list Bashy twice in every directory that reads the registry, so it is not made. The name is `io.dhnt/bashy`: the registry's documentation gives the reverse of the domain as the prefix.
- Domain roles: dhnt.io is the hub that agents reach and the bare link. tessaro.sh is the app people open to view and access. niwota.info is a person's or a team's page and workspace.

## Registry name setup (done 2026-12-08)

The MCP Registry proves a domain name with a key pair and one TXT record at the domain's apex. Read from the registry's documentation on 2026-12-08; the registry is a preview.

| Step | State |
|---|---|
| Ed25519 key pair generated | done |
| Private key stored in the vault as `mcp-registry-dhnt-io-ed25519-pem`; no local copy kept | done |
| TXT record at the dhnt.io apex, added beside the existing SPF record through the registrar's console (kb runbook `squarespace-dns-point-a-domain-at-the-front-door-live-browser`); SPF and MX unchanged; resolves on the authoritative server and two public resolvers | done |
| `mcp-publisher login dns --domain dhnt.io` with the key from the vault: the registry accepted the proof, so `io.dhnt/*` is ours. Logged out again; no publishing token is kept | done |
| Publish the entry | item C, with the owner's go |

The record:

```
dhnt.io. IN TXT "v=MCPv1; k=ed25519; p=gvvWA3dJQ0i/6LowYWM8DmdRK1hypy8IUi44voDg2z4="
```

The registry's HTTP alternative (a file at `/.well-known/mcp-registry-auth`) does not work for dhnt.io today, because the apex answers with a redirect and the registry does not follow redirects.

## Open owner decisions

1. Listing name. Recommended: "Bashy" as the product name in every store, published by dhnt, with the pitch as the subtitle. One name everywhere is what the pitch promises. The Sprint 772 packages were prepared under the Tessaro name and would be renamed in item B.
