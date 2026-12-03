# Research: the agent portal and the app bridge

Reference for Sprint 781 (2026-12-03). It records which applications people
use, how bashy reaches vendor assistants and everyday apps today, and the gaps
between that and one claim: a person adds bashy to their vendor assistant and
needs nothing else. Design: `design-portal-discovery.md`. Plan:
`sprint-781-master-execution-plan.md`.

## 1. The thesis

The common pattern today is an assistant inserted into an existing app, such
as a browser with an assistant panel. The owner's thesis (2026-12-03) is the
reverse: the vendor assistant becomes the portal, and a person never needs to
leave it. This extends the ruling in `design-agent-ui-portal.md`.

The intended journey:

1. A person opens the vendor assistant they already use.
2. They add bashy to it once.
3. bashy connects the apps they already use, and helps them find and add new
   ones, from inside the chat.

bashy is placed for this because it is one shell on Windows, macOS and Linux
and spans the six tiers from userland to cloud. Apps are reached on the
person's own machine, so the claim does not depend on each vendor admitting
each app.

## 2. What people use (2026)

Shares are "% who say they ever use", unless stated. Sources are in section 7.

### 2.1 United States adults, by age

Pew Research Center, 5,511 adults, 2026-01-30 to 2026-06-18.

| Rank | 18–29 | 30–49 | 50–64 | 65+ |
|---|---|---|---|---|
| 1 | YouTube 95 | YouTube 91 | YouTube 85 | YouTube 65 |
| 2 | Instagram 79 | Facebook 78 | Facebook 71 | Facebook 59 |
| 3 | Facebook 69 | Instagram 64 | Instagram 41 | Instagram 21 |
| 4 | TikTok 65 | TikTok 45 | WhatsApp 36 | WhatsApp 20 |
| 5 | Snapchat 56 | WhatsApp 39 | LinkedIn 32 | Nextdoor 18 |
| 6 | LinkedIn 41 | LinkedIn 37 | TikTok 31 | LinkedIn 13 |
| 7 | Reddit 40 | Reddit 35 | Nextdoor 19 | TikTok 11 |
| 8 | WhatsApp 37 | Snapchat 33 | Reddit 18 | X 7 |
| 9 | X 31 | Nextdoor 21 | X 17 | Reddit 6 |
| 10 | Nextdoor 10 | X 20 | Snapchat 13 | Snapchat 4 |

Pinterest, Threads and Bluesky have no 2026 age breakdown in this source.

United States teens (13–17, Pew, 2025-09-25 to 2025-10-09): YouTube roughly
nine in ten; TikTok and Instagram about six in ten or more each; Snapchat 55;
Facebook 31; WhatsApp 24; X 16.

### 2.2 Worldwide

By age, five platforms only (Pew, median of 37 countries, spring 2026).
YouTube and WhatsApp were not asked.

| Rank | 18–34 | 35–49 | 50+ |
|---|---|---|---|
| 1 | Facebook 78 | Facebook 74 | Facebook 59 |
| 2 | Instagram 77 | Instagram 57 | Instagram 29 |
| 3 | TikTok 64 | TikTok 44 | TikTok 26 |
| 4 | Snapchat 35 | X 16 | X 9 |
| 5 | X 29 | Snapchat 12 | Snapchat 4 |

All ages, share of internet users 16+ who used each in the past month (GWI,
second quarter 2026, through DataReportal): Facebook 58.1, Instagram 56.6,
YouTube 56.2, WhatsApp 54.9, Messenger 37.9, TikTok 36.1.

### 2.3 AI assistants, United States adults by age

Pew, 5,119 adults, 2026-02-17 to 2026-02-23.

| Assistant | All | 18–29 | 30–49 | 50–64 | 65+ |
|---|---|---|---|---|---|
| ChatGPT | 44 | 61 | 55 | 37 | 19 |
| Gemini | 24 | 30 | 34 | 20 | 11 |
| Copilot | 17 | 17 | 22 | 19 | 10 |
| Meta AI | 14 | 14 | 17 | 13 | 10 |
| Grok | 8 | 9 | 10 | 7 | 3 |
| Claude | 6 | 10 | 9 | 4 | 1 |
| Character.ai | 3 | 7 | 3 | 1 | 1 |

Any assistant: 66, 61, 42 and 23 by age group; daily use 31, 34, 19 and 7.
Teens (Pew, 2025): 64 use an assistant; ChatGPT 59, Gemini 23, Meta AI 20.

### 2.4 What this means for the bridge

- The same few apps lead in every group: YouTube, Facebook, Instagram,
  WhatsApp, TikTok, then Messenger, Snapchat, LinkedIn, Reddit, X, Nextdoor.
  bashy reaches almost none of them today (section 5).
- Four assistants cover most assistant use: ChatGPT, Gemini, Copilot and
  Meta AI. Copilot has no catalog entry yet; Meta AI admits no custom
  connector.
- No public 2026 source ranks all app categories by age, or ranks AI
  assistants by age worldwide. The tables above are social and communication
  apps and assistants only.

## 3. Vendor assistants: state on 2026-12-03

Catalog of record: `bashy/internal/agentos/connect_recipes.yaml`; levels L0
to L5 in `plan-vendor-integration-ranking.md`.

| Vendor assistant | State | Open item |
|---|---|---|
| ChatGPT, dots | Works: custom MCP server with OAuth; the dot inherits it | In-chat cards not shown live |
| Codex | Works: `install-agent codex --mcp`, hooks | No shell override on macOS |
| Claude | Works; guide-only connect because the consumer terms restrict automated access | In-chat cards not shown live |
| Claude Code | Works: shell, MCP, hooks, plugin files | None found |
| Duet | Waitlisted research preview | Whether it sees the account connector is unchecked |
| Gemini, Spark | Sign-in callback fix shipped | Live re-check owed after release train 779 |
| agy (Antigravity) | PATH shim, skills | No MCP config writer, no connect recipe |
| Meta AI | No custom connector on any plan; early access applied | Waits on the vendor |
| Muse CLI | PATH shim; settings file route recorded | No MCP config writer; settings note unverified |

Sprint 767 closed the shared groundwork: typed shape, room and app tools on
the gateway, the card framework, zero-touch connect and the catalog.

## 4. What bashy has for apps

| Capability | Where | State |
|---|---|---|
| Registered commands, live on the local MCP server | `bashy commands add`; `bashy/internal/agentos/mcp_registered.go` | Shipped; local server only |
| Toolbox: any MCP server, skill or tool by address | `bashy/examples/toolbox` (Sprint 756) | Shipped; bearer token only, no browser sign-in |
| Hand-written REST connector | tool YAML `http` mode, `yoke/pkg/toolcmd` | Shipped; one endpoint at a time |
| Service door: one verb per role, providers chosen by the person | `bashy/docs/service-rod-contract.md`, `bashy/examples/service-door` | Shipped; email and drive have Google only |
| Google Workspace and YouTube upload | `bashy/examples/google`, `bashy gws` | Shipped; each person brings a Google project |
| GitHub, cloud and SaaS command lines | `yoke/external/registry` | Shipped as passthroughs |
| Chat channels: Slack, Discord, Telegram, Matrix | `yoke/pkg/feed/adapters` | Shipped as optional bridges |
| Slack, Notion, Airtable API adapters | `yoke/external/apiadapters` | Library only; nothing imports it |
| The person's own signed-in browser | `bashy browser` live mode, site skills | Shipped; three site skills, none for an everyday app |
| Secrets | `bashy secret` | Shipped; no generic OAuth client or token store |
| In-chat cards | `bashy/internal/mcpcard` | Framework shipped; one caller (`notify status`) |

## 5. Gaps

| # | Gap | Evidence | Existing todo |
|---|---|---|---|
| 1 | Reach: what a person registers on their machine is not visible to a vendor assistant on the gateway | The gateway shaping profile is a fixed tool list; registered commands appear only on the local server | `0fbc6e9efdf8`, `fba8f4796ded`, `48bf7ee5df76` |
| 2 | No discovery and no guide: nothing finds the apps that fit a person, the routes to each or what their terms allow, and no starters exist for the most popular apps | The portal discovery note promised in `design-agent-ui-portal.md` was not written; kb is not a gateway tool | `c6e9e10f1067`, `c0bc18a82028` |
| 3 | App coverage: no path for WhatsApp, Messenger, Instagram, Facebook, TikTok, Snapchat, LinkedIn, Reddit, X, Nextdoor, YouTube read, Outlook and iCloud mail and calendar, Notion as a verb, music, maps, payments, RSS | Section 4 | `5cd6e365ecb6`, `c5ca9e3369d5`, `8d4a91d1c1b5`, `cd9d0870e0a2` |
| 4 | Sign-in: no generic OAuth client; the toolbox cannot attach servers that need a browser sign-in | Sprint 756 left OAuth out of its MVP | none |
| 5 | Vendor leftovers: agy and Muse CLI writers, Gemini and Spark re-check, endpoint spelling differs between the plugin files and the connect code | Section 3 | `2116756105bd`, `45b992a37f76` |
| 6 | Cards: every client in the four-vendor test showed the link fallback, never the inline card | Sprint 767 V12 | `a6bf3dddfb40` |

Limits that no sprint removes: several consumer apps offer no personal API
and their terms restrict automation. For those the honest floor is a record
with steps and a link, not an integration.

## 6. Prior work to reuse

- Sprint 756, the front door: `sprint-756-master-execution-plan.md`.
- Sprint 767, the vendor mesh: `sprint-767-master-execution-plan.md`.
- Sprint 771, vendor ranking and levels: `plan-vendor-integration-ranking.md`,
  `vendor-ranking-2026-12.md`.
- Connect docs: `gateway-connect.md`, `vendor-chat-gateway-mvp.md`, and the kb
  page `connect-vendor-agent-uis` in bashy.
- Communication channels and their waves: `comms-strategy.md`.

## 7. Sources

- Pew Research Center, "Americans' Use of Social Media in 2026":
  https://www.pewresearch.org/internet/fact-sheet/social-media/
- Pew Research Center, "Teens, Social Media and AI Chatbots 2025":
  https://www.pewresearch.org/2025/12/09/teens-social-media-and-ai-chatbots-2025/
- Pew Research Center, "Social media platform use around the world" (2026):
  https://www.pewresearch.org/global/2026/10/01/social-media-platform-use-around-the-world/
- Pew Research Center, "How opinions and use of AI differ by age" (2026):
  https://www.pewresearch.org/internet/2026/06/17/how-opinions-and-use-of-ai-differ-by-age/
- DataReportal, global social media statistics:
  https://datareportal.com/social-media-users
- DataReportal, Digital 2026 mid-year global update:
  https://datareportal.com/reports/digital-2026-mid-year-global-update-report
