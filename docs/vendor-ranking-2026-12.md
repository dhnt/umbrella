# Vendor ranking, December 2026

Story P1 of Sprint 771 (`docs/plan-vendor-integration-ranking.md`). Scored 2026-12-01.

One scored row per vendor, the facts behind each score with their source, and the starting integration
level. Every fact carries `verified: docs YYYY-MM-DD` (read on the vendor's own documentation) or
`verified: live YYYY-MM-DD` (observed in the product). Facts that rest on third-party pages are marked
**secondary**; what no source settled stays `unknown` and scores as `unknown`, never as a guess.

This document is the ranking input for P2 (catalog schema), P3 (next three assistant integrations) and P4
(services). It does not change code behaviour; the catalog entries this story added are listed in
§6.

## 1. Method

### Criteria and weights (from the plan)

| Criterion | Weight | 0 | 3 |
|---|---|---|---|
| Reach | 3 | a developer niche | hundreds of millions of consumers in our first markets (US, EU) |
| Openness | 3 | no custom MCP route at all | custom remote MCP with OAuth, self-serve, documented by the vendor |
| Free access | 2 | the custom connector needs a paid plan | a person with no subscription can use it |
| Collaboration fit | 2 | chat only | rooms, approvals, MCP Apps cards, cross-vendor circles |
| Effort | 1 | no route exists | already reachable with the catalog's existing fields |
| Risk | 1 | ban, waitlist or region risk | stable, documented, no policy exposure |

Each criterion is scored 0–3. **Effort and Risk are recorded already inverted**: 3 means *low* effort or
*low* risk, so the total is a plain weighted sum.

`score = 3·reach + 3·openness + 2·free + 2·collab + effort + risk`, maximum **36**.

Reach anchors, so the column is reproducible: **3** = hundreds of millions of consumer users in the US and
EU; **2** = tens of millions, or dominant inside a large professional segment; **1** = low millions or a
developer niche. "First markets" is why DeepSeek, Qwen and Kimi score 1 on reach despite large home
markets.

Ties break on reach, then openness, then free access.

### Levels (from the plan)

L0 catalog · L1 connects · L2 zero-touch · L3 in-chat UI · L4 collaboration · L5 listed. A level claim
here is a **docs** claim unless a live check is named: this story researched and scored, it did not run
live connects. Where the plan recorded a live result on 2026-12-01 the row says so and attributes it.

## 2. Assistants — scores

| # | Vendor | Reach | Open | Free | Collab | Effort | Risk | Score | Level today |
|---|---|---|---|---|---|---|---|---|---|
| 1 | VS Code Copilot | 2 | 3 | 3 | 2 | 3 | 3 | **31** | L2 route (one command) |
| 2 | Claude (Duet, Desktop, Cowork) | 2 | 3 | 2 | 3 | 2 | 2 | **29** | L1 (live, plan) |
| 3 | ChatGPT (dots, desktop) | 3 | 3 | 0 | 3 | 2 | 2 | **28** | L1 (live, plan) |
| 4 | Gemini (Spark) | 3 | 2 | 3 | 2 | 2 | 1 | **28** | L1 (docs; live re-check owed) |
| 5 | Goose | 1 | 3 | 3 | 2 | 3 | 3 | **28** | L0 |
| 6 | Grok | 2 | 3 | 2 | 1 | 3 | 1 | **25** | L0 (entry added) |
| 7 | Mistral Le Chat | 1 | 3 | 3 | 1 | 3 | 2 | **25** | L0 |
| 8 | OpenCode | 1 | 3 | 2 | 2 | 3 | 2 | **25** | L2 |
| 9 | Cline | 1 | 3 | 2 | 1 | 3 | 2 | **23** | L0 (entry added) |
| 10 | Kiro | 1 | 3 | 2 | 1 | 3 | 2 | **23** | L0 (entry added) |
| 11 | Claude Code | 1 | 3 | 0 | 3 | 3 | 2 | **23** | L2 |
| 12 | Meta AI / Muse | 3 | 2 | 1 | 1 | 2 | 1 | **22** | L0 hosted · L2 route (CLI) |
| 13 | Perplexity | 2 | 3 | 0 | 1 | 3 | 2 | **22** | L0 (entry added) |
| 14 | Kilo Code | 1 | 3 | 1 | 1 | 3 | 2 | **21** | L0 |
| 15 | Codex CLI | 1 | 3 | 0 | 2 | 3 | 2 | **21** | L2 |
| 16 | Cursor | 1 | 3 | 0 | 2 | 3 | 2 | **21** | L0 (entry added) |
| 17 | Antigravity (CLI and IDE) | 1 | 3 | 1 | 1 | 2 | 2 | **20** | L0 |
| 18 | Qwen (Qwen Code) | 1 | 2 | 1 | 1 | 2 | 1 | **16** | L0 (entry added) |
| 19 | Kimi (Kimi CLI) | 1 | 2 | 1 | 1 | 2 | 1 | **16** | L0 |
| 20 | Microsoft Copilot (consumer) | 3 | 0 | 0 | 0 | 0 | 1 | **10** | L0, cannot reach L1 |
| 21 | DeepSeek | 1 | 1 | 1 | 0 | 1 | 1 | **10** | L0 |

## 3. Assistants — the facts behind the scores

### 1. VS Code Copilot — 31, L2 route

- Openness 3: a remote MCP server is added from the command line with
  `code --add-mcp '{"name":"…","type":"http","url":"…"}'`, which writes the user-profile configuration;
  there is also an `MCP: Add Server` palette flow, an MCP gallery in the Extensions view and a
  `code:mcp/install?{json}` URL handler. `verified: docs 2026-12-01`
  (<https://code.visualstudio.com/docs/copilot/customization/mcp-servers>, and the configuration
  reference in `microsoft/vscode-docs` `docs/agents/reference/mcp-configuration.md`).
- Free access 3: GitHub's documentation states the GitHub MCP server "is available to all GitHub users
  regardless of plan type", and the `MCP servers in Copilot` policy applies only to members on Copilot
  Business or Copilot Enterprise — Copilot Free, Pro and Pro+ are not governed by it. Agent mode and MCP
  are listed on the Free plan; usage counts against Free's monthly allowance.
  `verified: docs 2026-12-01`
  (<https://docs.github.com/en/copilot/how-tos/provide-context/use-mcp/use-the-github-mcp-server>).
- Collaboration fit 2: tool calls and agent mode, no in-chat MCP Apps cards documented.
- Effort 3: expressible today as a `cli.argv` catalog entry (added in §6). Risk 3: documented, stable,
  no plan or region gate for the free tier.
- Reach 2: the editor's installed base is large but developer-only.

### 2. Claude — 29, L1

- Openness 3: custom connectors by remote MCP URL on claude.ai; Claude Desktop runs local (stdio) MCP
  servers and one-file `.mcpb` desktop extensions; Claude Code adds a server with
  `claude mcp add --transport http --scope user …`. Already the catalog's `claude` recipe.
  `verified: docs 2026-12-01` (catalog sources: <https://claude.com/download>,
  <https://code.claude.com/docs/en/desktop-linux>,
  <https://support.claude.com/en/articles/11725091-when-to-use-desktop-and-web-connectors>).
- Free access 2 (`limited`): the free plan allows **one** custom connector. The help-centre article that
  states this was not retrievable from this host on 2026-12-01 (`support.claude.com` article 11503834
  returned 404 and the newer article id did not resolve); several **secondary** pages quote the wording
  consistently, and the catalog already records `custom: limited, limit: 1 custom connector`.
  `verified: docs 2026-12-01`, secondary.
- Collaboration fit 3: connectors work on web, mobile, Cowork, Desktop and Claude Code, which is the
  cross-surface shape circles need. Duet is a research preview behind a waitlist (US, India, Indonesia,
  Brazil, Japan) and needs Pro, Max or Ultra — `verified: live 2026-12-01` (plan/catalog,
  <https://claude.com/product/claude-duet>).
- Risk 2: the consumer terms bar automated access to the services, so the connector form is
  **guide-only** — bashy must never drive it. Effort 2: L3 cards and the Duet live check remain.

### 3. ChatGPT — 28, L1

- Openness 3: a custom MCP server is added by URL with OAuth from the plugin directory; the desktop app
  runs local STDIO servers and a Streamable HTTP server by URL through the configuration it shares with
  the Codex CLI. Already the catalog's `chatgpt` recipe (and `dots` reuses it).
  `verified: docs 2026-12-01` (<https://learn.chatgpt.com/docs/extend/mcp>,
  <https://learn.chatgpt.com/docs/app>).
- Free access 0: custom MCP servers need Plus, Pro, Business, Enterprise or Edu. The catalog notes that
  sources disagree on read versus write per plan; both are **secondary**. `verified: docs 2026-12-01`.
- Collaboration fit 3: dots is the always-on agent surface and the pull loop target (V6).
- Effort 2, Risk 2: automation of the person's own connector form is `allowed` under the terms as the
  catalog records it, so this is the one vendor bashy may fill in-browser; the plan gate remains.

### 4. Gemini — 28, L1 by docs

- Openness 2: the Gemini app registers a custom MCP server by URL (Connected Apps, "+ Custom"), but
  Google documents no local MCP servers for the Gemini desktop app and names the web and mobile apps,
  not the desktop app, as where a custom app is used. `verified: docs 2026-12-01`
  (<https://support.google.com/gemini/answer/17209137?hl=en>, <https://gemini.google/desktop/>).
- Free access 3: no fee found for the custom app; conditions are US, 18 or older, a personal Google
  account, Keep Activity on, the web app, English. Sources are **secondary**. `verified: docs 2026-12-01`.
- Risk 1: the conditions above are the risk — eligibility, region and an Activity setting can each
  remove the route, and the plan records L1 having been blocked until app v0.18.84.
- Effort 2: the catalog entry exists; what is owed is a **live** L1 re-check, which this story did not run.

### 5. Goose — 28, L0

- Openness 3: a remote Streamable HTTP extension is added by `goose configure` → *Add Extension* →
  *Remote Extension (Streamable HTTP)*, per session with
  `goose session --with-streamable-http-extension "<url>"`, by a `goose://extension?url=…&type=streamable_http&…`
  deeplink, or in `~/.config/goose/config.yaml` under `extensions:` with `type: streamable_http` and a
  `uri:` key. `verified: docs 2026-12-01`
  (<https://goose-docs.ai/docs/getting-started/using-extensions/>).
- Free access 3: goose is an open-source agent that brings its own model, so it costs nothing beyond the
  model a person already has. `verified: docs 2026-12-01` (same page; it states no pricing).
- **No catalog entry added**: the configuration file is YAML and the entry needs a boolean `enabled`, and
  the deeplink scheme is not HTTPS — neither fits `cli.settings_file` (JSON) or `install_url` (HTTPS).
  The route is zero-touch for a person today; expressing it in the catalog is a P2 schema question, not a
  P1 fact gap. Effort 3 refers to that person-facing route.

### 6. Grok — 25, L0, catalog entry added

- Openness 3: xAI documents "bring your own MCP": `grok.com/connectors` → **New Connector** → **Custom**,
  enter the MCP server URL and complete any required authentication; Grok then discovers the server's
  tools. The server must be reachable on the public internet (a local server needs a tunnel).
  `verified: docs 2026-12-01` (<https://docs.grok.com/grok/connectors>; the old `docs.x.ai/grok/connectors`
  301-redirects there).
- Free access 2: the page says connectors are "available to all Grok users" but states nothing specific
  about the custom MCP option, and Business/Enterprise members need a team admin to provision a connector
  in the cloud console first. **Secondary** pages conflict on whether custom connectors are paid-only, so
  the catalog records `custom: unknown` with those conditions. `verified: docs 2026-12-01`.
- Collaboration fit 1: tool calls only; no MCP Apps card surface documented. Risk 1: policy volatility and
  the admin-provisioning requirement on business tiers.

### 7. Mistral Le Chat — 25, L0

- Openness 3: *Connectors* → **+ Add Connector** → **Custom MCP Connector** tab; fields are connector
  name (no spaces or special characters), server URL and an optional description; authentication is
  detected automatically and supports none, HTTP Bearer or Basic, and OAuth 2.1 with dynamic client
  registration and a consent flow. `verified: docs 2026-12-01`
  (<https://docs.mistral.ai/le-chat/knowledge-integrations/connectors/mcp-connectors>).
- Free access 3: the feature is administrator-only, and the page states that "on Free, Pro, and Student
  plans, the account owner is the administrator by default" — so an individual on the free plan can add
  one. The page does not say explicitly that custom connectors are included on Free.
  `verified: docs 2026-12-01`.
- **No catalog entry added**: a guided recipe needs a `settings` URL and Mistral documents no URL for the
  Connectors page, only the in-app path. `https://chat.mistral.ai/` answered 403 to a plain HTTPS probe
  from this host, which neither confirms nor refutes it, so the URL stays `unknown`. P3 fills it from the
  live product when it takes Le Chat to L1.
- Naming: **secondary** pages claim Le Chat was renamed "Vibe" (dated variously 2026-05-28 and
  2026-08-12). The official docs path is still `/le-chat/`; `/vibe/…` 404s. Treat the rename as unverified.

### 8. OpenCode — 25, L2

- Openness 3: `opencode mcp add bashy-shapeware --global --url <endpoint>`, already in the catalog.
  `verified: docs 2026-12-01` (<https://opencode.ai/docs/mcp-servers/>).
- Free access 2, and **this corrects the plan**: OpenCode Zen lists twelve $0 models (Big Pickle,
  Tidepool Alpha Free, Seaglass Alpha Free, Iceman Free, DeepSeek V4.1 Flash Free, Beam Free, Flint 40B
  Free, Hy4 flash Free, MiMo-V2.6-Flash Free, Nemotron 3.5 Lightning Free, Nemotron 3.5 Super VL Free,
  Jev 1.13 Free), but the page states "free-tier chat models require OpenCode" and the setup is to "sign
  in with your OpenCode account". So the free floor is **free of charge, not account-free** — the plan's
  "no account" line is wrong. Several models are time-limited and Beam Free is region-restricted.
  `verified: docs 2026-12-01` (<https://opencode.ai/docs/zen>).
- Risk 2: the free model list is explicitly temporary, so the "keep the free models list current" task in
  the plan is the right standing work.

### 9. Cline — 23, L0, catalog entry added

- Openness 3: `cline mcp add <name> <url> --transport http --yes` (the flag accepts `http`,
  `streamable-http` or `streamableHttp` and normalises them), settings at
  `~/.cline/data/settings/cline_mcp_settings.json`, overridable with `CLINE_MCP_SETTINGS_PATH`.
  `verified: docs 2026-12-01` (<https://docs.cline.bot/mcp/configuring-mcp-servers>).
- Free access 2: the extension is open source and brings its own key or provider, so no subscription is
  needed for the connector itself; which providers are free is out of scope here.
- Gotcha for the catalog: a JSON entry without `"type": "streamableHttp"` falls back to legacy SSE, so the
  CLI route (which normalises it) is preferred over writing the settings file.

### 10. Kiro — 23, L0, catalog entry added

- Openness 3: MCP servers live in `~/.kiro/settings/mcp.json` (user) and `.kiro/settings/mcp.json`
  (workspace, which overrides it) under `mcpServers`; a remote server takes `url` (HTTPS, or HTTP for
  localhost), optional `headers` and an `oauth` block, and Kiro connects with no restart.
  `verified: docs 2026-12-01` (<https://kiro.dev/docs/mcp/configuration/>, <https://kiro.dev/docs/mcp/servers/>).
- Free access 2: "New users can start with the perpetual Kiro Free tier, which includes 50 credits per
  month" — open-weight models and Claude Sonnet 4.5 with limits; free users cannot buy add-on credits and
  stop until the monthly reset; the free tier is not offered for Kiro Enterprise or AWS GovCloud (US).
  `verified: docs 2026-12-01` (<https://kiro.dev/pricing/>).

### 11. Claude Code — 23, L2

- Openness 3: `claude mcp add --transport http --scope user bashy-shapeware <endpoint>` — already the
  `cli` block of the catalog's `claude` recipe. `verified: docs 2026-12-01`.
- Free access 0: Claude Code needs a paid Claude plan or API credits.
- Collaboration fit 3: skills, plugins and the shared-room shape make it the best cross-vendor citizen
  among the CLIs; it is also the reference client in several vendors' own docs (Slack, Dropbox, Notion).

### 12. Meta AI / Muse — 22, L0 hosted

- Openness 2, split by surface. The hosted Meta AI settings have **no custom connector URL field**; a
  third party applies for the Meta AI Connectors early-access preview. `verified: live 2026-12-01`
  (catalog, <https://dev.meta.ai/products/connectors>). The Muse CLI does take a server: the catalog
  writes `.muse/settings.json` → `mcpServers` → `{type: streamable_http, url}`, which is an L2 route.
- Free access 1: no custom connector by URL on any plan for the hosted assistant; the CLI route's cost is
  `unknown`. Reach 3 is the WhatsApp/Instagram/Facebook distribution, which is why this row keeps
  attention despite the score.
- Desktop: macOS only, no MCP or connector support named. `verified: docs 2026-12-01`
  (<https://ai.meta.com/meta-ai/download/>).

### 13. Perplexity — 22, L0, catalog entry added

- Openness 3: *Plugins* (<https://www.perplexity.ai/computer/plugins>) → **Add custom** → **Add MCP
  connector** → **Remote**; fields are a name up to 64 characters and an `https://` MCP server URL, with
  authentication (None, API Key, or OAuth 2.0 — client id and secret when the server has no dynamic client
  registration), transport and network access under *Advanced*, plus a risk acknowledgement.
  Organisation-wide connectors are added at <https://www.perplexity.ai/account/org/connectors> and start
  turned off. `verified: docs 2026-12-01`
  (<https://www.perplexity.ai/help-center/en/articles/13915507-adding-custom-remote-connectors>).
- Free access 0: the 2026-03-13 changelog says Pro, Max and Enterprise subscribers can connect over MCP;
  the help-centre article names no consumer plan at all. `verified: docs 2026-12-01`
  (<https://www.perplexity.ai/changelog/what-we-shipped---march-13-2026>).
- Also: local MCP servers are supported on the Mac app through a helper (**secondary**); for members of an
  organisation an administrator must first enable "Allow members to add custom connectors", off by default.

### 14. Kilo Code — 21, L0

- Openness 3: MCP servers go under a top-level `mcp` key in `kilo.jsonc` with `"type": "remote"` and a
  `url`; Kilo tries Streamable HTTP first and falls back to SSE. Global configuration is
  `~/.config/kilo/kilo.json(c)`; the legacy `.kilocode/mcp.json` with `mcpServers` and
  `"type": "streamable-http"` is still loaded. There is a `kilo mcp add` command, whose exact argument
  order this story did not verify. `verified: docs 2026-12-01`
  (<https://kilo.ai/docs/automate/mcp/using-in-kilo-code>).
- **No catalog entry added**: writing `kilo.jsonc` would mean a non-`mcpServers` map and a JSONC file, and
  the `kilo mcp add` syntax is unverified — both would be guesses. Free access 1 (`unknown`): the editor is
  open source and brings its own key, but no plan page was read.

### 15. Codex CLI — 21, L2

- Openness 3: `codex mcp add bashy-shapeware --url <endpoint>` — already in the catalog; the server lands
  in the configuration the ChatGPT desktop app and the IDE extension share.
  `verified: docs 2026-12-01` (<https://learn.chatgpt.com/docs/extend/mcp>).
- Free access 0: the CLI needs a paid ChatGPT plan or API credits.

### 16. Cursor — 21, L0, catalog entry added

- Openness 3: a remote server is `{"url": "…", "headers": {…}}` under `mcpServers` in `~/.cursor/mcp.json`
  (global) or `.cursor/mcp.json` (project, which wins on a name clash); there is also a one-click install
  deeplink, `cursor://anysphere.cursor-deeplink/mcp/install?name=$NAME&config=$BASE64_CONFIG`, which shows
  an install dialog and then writes `~/.cursor/mcp.json`. `verified: docs 2026-12-01`
  (<https://cursor.com/docs/mcp/install-links>).
- Free access 0: Cursor's plan pages list MCP servers, hooks and skills as paid-plan features, with the
  free Hobby plan limited to Agent, Chat and Tab. The official pricing pages were **not retrievable from
  this host** on 2026-12-01 (`cursor.com/pricing` and the legacy-plans page both answered a cross-host
  308 to the fetcher, while `cursor.com/docs/…` fetched normally), so this score rests on **secondary**
  pages that agree with each other. Re-verify before P3 spends on Cursor.
- Note for operators: the deeplink's `command` and `url` parameters were used in a documented attack
  (Proofpoint, "CursorJack", **secondary**), so bashy should offer the deeplink, never pre-approve it.

### 17. Antigravity (CLI and IDE) — 20, L0

- Openness 3: `mcp_config.json` under `mcpServers`, globally at `~/.gemini/config/mcp_config.json` and
  per workspace at `<workspace>/.agents/mcp_config.json`, shared by Antigravity 2.0, the IDE and the CLI.
  A remote server **must** use Streamable HTTP and the endpoint key is **`serverUrl`** — `url` and the
  legacy `httpUrl` load no tools. `verified: docs 2026-12-01` (<https://antigravity.google/docs/mcp/>).
- **No catalog entry added**: the `serverUrl` key does not fit the catalog's settings-file installer, which
  identifies an existing entry by its `url` field and would refuse to re-add or update one. Recording the
  `serverUrl` requirement is the useful P1 output; teaching the installer that key is a small P2/P3 repair.
- Effort 2, Free access 1 (`unknown`): no plan page for Antigravity was read.

### 18. Qwen — 16, L0, catalog entry added

- Openness 2, split by surface: Qwen Code adds a server with
  `qwen mcp add --scope user --transport http <name> <url>` (also stdio and SSE, `--header`, OAuth flags),
  stored in `~/.qwen/settings.json` under `mcpServers`. `verified: docs 2026-12-01`
  (<https://qwenlm.github.io/qwen-code-docs/en/users/features/mcp/>). For the **Qwen Chat web app** no
  official route to add a custom MCP server was found; one **secondary** analysis reports the relevant
  endpoints return 404. Hosted route: `unknown`, leaning none.
- Free access 1 (`unknown`): no plan page read. Risk 1: region and account conditions unexamined.

### 19. Kimi — 16, L0

- Openness 2: bashy's own fleet catalog drives the Kimi CLI through `~/.kimi/mcp.json` → `mcpServers`
  (`docs/agentic-cli-support.md`), and **secondary** pages describe an "MCP Servers" panel in the Kimi
  playground. Moonshot's own API documentation is explicit that MCP is the client's job, not the
  chat-completions endpoint's. `verified: docs 2026-12-01`, secondary for the vendor-side claims.
- **No catalog entry added**: the settings path rests on a repo-internal fact plus secondary pages, not on
  a Moonshot page. Confirm against vendor documentation before adding one.

### 20. Microsoft Copilot (consumer) — 10, L0, cannot reach L1

This is the plan's open question, and the answer is no.

- Openness 0: the support article "Connect Microsoft Copilot to other services with connectors" states it
  applies to "Personal Microsoft accounts - Microsoft 365 Personal, Family, Premium, Pro" and lists a
  fixed set of first-party connectors — OneDrive, Outlook.com (mail, calendar, contacts), Google Drive,
  Gmail, Google Calendar and Contacts. It does not mention Model Context Protocol, custom connectors or
  adding a server. `verified: docs 2026-12-01`
  (<https://support.microsoft.com/en-us/microsoft-copilot/connecting-microsoft-copilot-to-other-services>).
- Where MCP does exist at Microsoft, it is **administrator-scoped and work-account only**: Microsoft 365
  Copilot custom federated connectors are created in the admin centre ("Connect to MCP server", base URL,
  OAuth 2.0 with a pre-registered client id), and Copilot Studio adds an MCP server as an agent tool with a
  paid licence and a Streamable HTTP server. `verified: docs 2026-12-01`
  (<https://learn.microsoft.com/en-us/microsoft-365/copilot/connectors/set-up-custom-federated-connectors>,
  <https://learn.microsoft.com/en-us/microsoft-copilot-studio/mcp-add-existing-server-to-agent>).
- Consequence for P3: **do not** spend one of the next three integrations on consumer Copilot. The
  valuable Microsoft route is the *service* — Graph on a personal account (§4) — not the assistant. The
  enterprise MCP paths are explicitly out of scope per the plan's non-goals.
- Effort 0 because no route exists; reach stays 3, so this row is re-checked on a vendor trigger.

### 21. DeepSeek — 10, L0

- Openness 1: no official documentation was found for the DeepSeek consumer chat app acting as an MCP
  client with custom connectors. DeepSeek's documented MCP support is in **DSH** (DeepSeek Harness), which
  bridges stdio and remote Streamable HTTP servers through its profile configuration; bashy already ships
  a DSH fleet recipe (`examples/fleet/tools/`, `docs/agentic-cli-support.md`). A community "MCP Center"
  settings UI for DSH exists (**secondary**). `verified: docs 2026-12-01`.
- Free access 1 (`unknown`), Collaboration 0, Risk 1. Reach 1 in our first markets.
- Most published "DeepSeek MCP" material is the reverse direction — servers that expose DeepSeek models to
  other clients — and is not evidence of client support.

## 4. Services — scores

Services are scored on the same criteria, read as: **openness** = a documented public API or MCP server a
person's own account can use; **collaboration fit** = whether the service can issue a *time-boxed
reference* (an expiring, read-only link), which the thin-hub rule prefers over moving bytes.

| # | Service | Reach | Open | Free | Collab | Effort | Risk | Score | Level today |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Google (Gmail, Drive, Calendar) | 3 | 3 | 3 | 3 | 3 | 2 | **35** | L2 (`bashy google`) |
| 2 | Microsoft (Outlook, OneDrive) | 3 | 3 | 3 | 3 | 1 | 2 | **33** | L0 → P4 |
| 3 | GitHub | 2 | 3 | 3 | 2 | 3 | 3 | **31** | L2 (`bashy gh`) |
| 4 | Dropbox | 1 | 3 | 2 | 2 | 2 | 2 | **24** | L0 |
| 5 | Notion | 1 | 3 | 2 | 2 | 2 | 2 | **24** | L0 |
| 6 | Slack | 2 | 2 | 1 | 2 | 1 | 1 | **20** | L0 (optional bridge) |
| 7 | WhatsApp | 3 | 1 | 1 | 1 | 0 | 0 | **16** | L0 (optional bridge) |
| 8 | Apple iCloud | 3 | 0 | 0 | 0 | 0 | 1 | **10** | L0, no API route |

### Google — 35, L2

- Openness 3 and Effort 3: public REST APIs with consumer OAuth, already used by `bashy google`; Google
  also publishes first-party remote MCP servers for Workspace (for example Docs at
  `https://docsmcp.googleapis.com/mcp/v1`), configured with `serverUrl`.
  `verified: docs 2026-12-01` (<https://developers.google.com/workspace/guides/configure-mcp-servers>).
- Collaboration fit 3: Drive's `permissions` resource carries `expirationTime` (RFC 3339), which is a real
  time-boxed reference — with two limits worth recording: it can be set only on `user` and `group`
  permissions (not on `anyone` link sharing) and not more than one year ahead.
  `verified: docs 2026-12-01`
  (<https://developers.google.com/workspace/drive/api/reference/rest/v3/permissions>).
- Risk 2: sensitive and restricted scopes need OAuth app verification, which is the standing exposure.

### Microsoft (Outlook, OneDrive) — 33, L0

- Openness 3: Microsoft Graph with delegated permissions on a **personal** Microsoft account
  (`Files.ReadWrite` as least privileged for files). `verified: docs 2026-12-01`.
- Collaboration fit 3, and this is the strongest time-boxed reference of the eight:
  `POST /me/drive/items/{id}/createLink` takes `type` (view, edit, embed), `scope` (anonymous,
  organization, users), an optional `password` (OneDrive Personal only) and an optional
  **`expirationDateTime`** (`yyyy-MM-ddTHH:mm:ssZ`). Links do not expire unless that is set or an
  organisation policy enforces it. `verified: docs 2026-12-01`
  (<https://learn.microsoft.com/en-us/graph/api/driveitem-createlink?view=graph-rest-1.0>).
- Effort 1: this is new work — an app registration, consumer OAuth and a `bashy` source/destination verb.
  That is exactly P4's scope, and this score says P4 should start with Microsoft rather than Apple.
- Note: the docs are mildly inconsistent about which `expirationDateTime` behaviour is personal-only; the
  v1.0 `createLink` request parameter is not marked personal-only. Confirm live in P4.

### GitHub — 31, L2

- Openness 3: the official GitHub MCP server is "available to all GitHub users regardless of plan type",
  authenticated by signing in from the IDE or with a personal access token carrying the needed scopes; a
  tool that needs a paid feature still needs that licence. `verified: docs 2026-12-01`
  (<https://docs.github.com/en/copilot/how-tos/provide-context/use-mcp/use-the-github-mcp-server>).
- Collaboration fit 2: no first-class expiring link for repository content; the nearest things (action
  artifact download URLs, signed asset URLs) are incidental rather than a documented product feature.
- Effort 3: `bashy gh` already exists. Risk 3: stable and well documented.

### Dropbox — 24, L0

- Openness 3: two official remote MCP servers — files at `https://mcp.dropbox.com/mcp` and Dash at
  `https://mcp.dropbox.com/dash` — with dynamic client registration for a trusted client set (Claude Code,
  Claude web, ChatGPT, Cursor); other clients first create a Dropbox app for credentials
  (`files.metadata.read`, `files.content.read/write`, `sharing.write`).
  `verified: docs 2026-12-01` (<https://help.dropbox.com/integrations/connect-dropbox-mcp-server>,
  <https://help.dropbox.com/integrations/set-up-MCP-server>).
- Free access 2: a free Basic account exists; the MCP servers are described as beta.
- Collaboration fit 2: shared-link expiry is a paid-plan feature, so a free account's link is not
  time-boxed. Ranked above Notion on the tie because a file store is the direct fit for share-docs.

### Notion — 24, L0

- Openness 3: hosted remote server at `https://mcp.notion.com/mcp` (Streamable HTTP, legacy SSE at
  `/sse`), user OAuth with dynamic client registration (RFC 7591) and discovery at
  `/.well-known/oauth-authorization-server`; it honours the authorising user's existing permissions.
  Bearer-token automation needs either self-hosting or a workspace-owner MCP token on Business/Enterprise.
  `verified: docs 2026-12-01` (<https://developers.notion.com/guides/mcp/get-started-with-mcp>,
  <https://developers.notion.com/docs/hosting-open-source-mcp>).
- Collaboration fit 2: public page links, no documented expiry.

### Slack — 20, L0, optional bridge

- Openness 2 rather than 3: the official server is at `https://mcp.slack.com/mcp` (JSON-RPC 2.0 over
  Streamable HTTP) with confidential OAuth, **but an MCP client must be a registered Slack app with a
  hardcoded app id, and only directory-published or internal apps may use MCP — Slack does not support
  dynamic client registration**, and a workspace admin approves the app. A user may have at most five
  active MCP servers. `verified: docs 2026-12-01` (<https://docs.slack.dev/ai/slack-mcp-server/>).
- Effort 1 and Risk 1 both come from that: reaching L1 needs a published or internal Slack app plus an
  admin approval, which no catalog data can shortcut. Consistent with the plan keeping messengers as
  optional bridges.

### WhatsApp — 16, L0, optional bridge

- Openness 1: the Cloud API is a business platform. A number already registered on consumer WhatsApp or the
  Business app cannot be used without removing it there (outside the limited Coexistence countries), and
  production use needs a Meta business portfolio and business verification. There is no path for an
  individual on their own personal number. `verified: docs 2026-12-01`
  (<https://developers.facebook.com/documentation/business-messaging/whatsapp/solution-providers/get-started-for-solution-partners/>;
  the consumer-number and Coexistence details are corroborated by **secondary** pages).
- Free access 1: the API itself is free to call, with per-message billing. Risk 0: the highest policy and
  account-loss exposure of the eight. Effort 0: there is no individual route to build on.

### Apple iCloud — 10, L0, no API route

- Openness 0: **there is no public iCloud Drive API.** CloudKit Web Services
  (`api.apple-cloudkit.com`, API token plus web auth token, or a server-to-server ECDSA key) reaches only
  records in *your own app's* container — public, private or shared database — not the user's iCloud Drive
  files. Sign in with Apple is identity only. Share links go through `CKShare` inside your own container,
  and a share's URL exists only after it is saved to the server.
  `verified: docs 2026-12-01`
  (<https://developer.apple.com/library/archive/documentation/DataManagement/Conceptual/CloudKitWebServicesReference/SettingUpWebServices.html>;
  the "no iCloud Drive server API" statement is Apple developer-forum material and third-party analysis —
  **secondary** — because Apple documents the absence by omission).
- Consequence for P4: iCloud cannot reach L1 as an API integration. The honest route for an owner's iCloud
  Drive is the **local filesystem on their own Mac** (the iCloud Drive folder, read by bashy on the host
  that is already paired), which is a tier-1 userland path and not a service connector at all. P4 should
  take Microsoft first and record iCloud as local-only with this reason.

## 5. Findings — what this changes in the plan

1. **Claude outranks ChatGPT** (29 vs 28), on one fact: the free plan allows one custom connector, where
   ChatGPT requires Plus or above. The plan's starting order had them the other way round.
2. **VS Code Copilot is the highest-scoring row** (31): maximal openness, MCP on the free Copilot plan, and
   a one-command install. The plan rated it rank 5 at L0; it is better read as a near-complete L2.
3. **Microsoft Copilot (consumer) cannot reach L1** — no custom MCP on personal accounts. It should leave
   P3's candidate list; the Microsoft *service* via Graph is the route worth building (§4).
4. **Apple iCloud has no API route** and should drop to last among services. P4's iCloud leg is a
   local-filesystem story on the owner's own Mac, or it is nothing.
5. **The plan's "OpenCode, no account" is wrong**: the $0 Zen models require an OpenCode account. The free
   *floor* is still real — free of charge — but the account-free claim must not be repeated.
6. **P3's next three** by score among hosted assistants not yet at L1: **Grok** (25), **Mistral Le Chat**
   (25), **Perplexity** (22). Each has a documented self-serve custom-connector route; Perplexity's needs a
   paid plan, which is a recorded cost, not a blocker.
7. **Two small catalog repairs surfaced**, both P2/P3 sized, neither done here: the settings-file installer
   identifies an existing entry by its `url` key, which excludes Antigravity's `serverUrl`; and it writes
   JSON only, which excludes Goose's YAML `config.yaml`. Both are why those two rows have no entry despite
   scoring 20 and 28.
8. **Two vendor URLs moved**: `docs.x.ai/grok/connectors` → `docs.grok.com/grok/connectors` (301), and the
   Claude help-centre article on custom connectors did not resolve from this host. The monthly re-verify
   cadence (P5) should treat a moved or 404 source as a finding, not a transient.

## 6. Catalog entries added or updated

In bashy `internal/agentos/connect_recipes.yaml`, using the existing fields only (`settings`, `steps`,
`free_tier`, `automation`, `desktop`, `reference`, `cli`); `rank`, `score` and `level` are P2's.

| Entry | Route | Source |
|---|---|---|
| `grok` | guided sheet: `grok.com/connectors` → New Connector → Custom | <https://docs.grok.com/grok/connectors> |
| `perplexity` | guided sheet: Plugins → Add custom → Add MCP connector → Remote | Perplexity help centre 13915507 |
| `vscode` | `code --add-mcp '{"name":…,"type":"http","url":…}'` | code.visualstudio.com MCP servers |
| `cursor` | `~/.cursor/mcp.json` → `mcpServers` → `{url}` | <https://cursor.com/docs/mcp/install-links> |
| `kiro` | `~/.kiro/settings/mcp.json` → `mcpServers` → `{url}` | <https://kiro.dev/docs/mcp/configuration/> |
| `cline` | `cline mcp add bashy-shapeware <endpoint> --transport http --yes` | <https://docs.cline.bot/mcp/configuring-mcp-servers> |
| `qwen-code` | `qwen mcp add --scope user --transport http bashy-shapeware <endpoint>` | qwenlm.github.io qwen-code docs |

Deliberately **not** added, each with its reason above: Mistral Le Chat (no documented Connectors URL),
Goose (YAML config, non-HTTPS deeplink), Antigravity (`serverUrl` key), Kilo Code (unverified
`kilo mcp add` syntax, JSONC), Kimi (no vendor-side source), Microsoft Copilot consumer (no route),
DeepSeek (no consumer client route).

## 7. Unknowns left open

These stay `unknown`; none was filled with an assumption.

- Grok: whether the custom MCP option itself is free-plan available (the page says connectors are, and
  says nothing about custom).
- Mistral Le Chat: the Connectors page URL; whether custom connectors are stated as included on Free; the
  Le Chat → Vibe rename.
- Cursor: the official plan table for MCP on the free Hobby plan (pricing pages unreachable from this host
  on 2026-12-01).
- Antigravity, Kilo Code, Kimi, Qwen, DeepSeek: free-tier terms for the connector route.
- Qwen Chat and DeepSeek chat: whether any hosted custom-connector route exists at all.
- Gemini: the **live** L1 re-check the plan owes after v0.18.84.
- Claude: a retrievable official source for the one-connector free limit.
- Every L1 claim in §2 that is attributed to the plan's 2026-12-01 live run rather than to a run in this
  story.
