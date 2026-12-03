# Sprint 781 master execution plan — the app bridge

Owner review 2026-12-03: plan approved for filing in backlog. The sprint is
not started; review it again before a manager is assigned.

Findings: `research-agent-portal-app-bridge.md`. Design:
`design-portal-discovery.md`.

## Goal

A person adds bashy to their vendor assistant once and can find, add and use
their everyday apps from the chat, on Windows, macOS and Linux.

## The gap, and why this is the smallest change

Sprint 767 connected vendor assistants to bashy. Sprint 756 let bashy attach
any tool by address. The two do not meet: what a person adds on their machine
is not visible from the assistant, and nothing tells the assistant which apps
exist or how to add them. The fix is one data file, one skill-script, one
gateway route and one sign-in flow. Alternatives rejected: a hand-built
connector per app (no end, and most consumer apps have no personal API);
listing every registered command natively on the gateway first (larger; kept
as todo `0fbc6e9efdf8`).

## Scope

| # | Story | Repository | Depends on | Acceptance |
|---|---|---|---|---|
| B1 | App catalog: `examples/apps/apps.yaml`, schema test, about 30 top apps seeded at A0 with guide, link and terms basis | bashy | none | Schema test passes; every app in the research tables has an entry |
| B2 | `bashy apps find/list/add/check`, registered by defaults | bashy | B1 | Unit tests with a fake `bashy`; `add --dry-run` prints the route; same output on three systems |
| B3 | Browser sign-in (OAuth) for toolbox-attached MCP servers; tokens in `bashy secret` | bashy | none | A fake authorization server round trip; token refresh; no token in logs |
| B4 | Gateway: member-host `list_tools` and `run_tool`, and `apps_find/apps_list/apps_add` | bashy and the hosted service | B2 | Gateway unit tests; the hosted side is filed in its own store against the public contract |
| B5 | Guide: `next_steps`, skill text, kb page "add your apps from your assistant", kb as gateway tools | bashy | B2 | kb page passes the kb lint; adopts `c6e9e10f1067` |
| B6 | Proof apps, one per route: YouTube read (`api`), Notion (`mcp`), Slack and Telegram messaging (`channel`), Reddit read (`api`), WhatsApp, Instagram, Facebook and TikTok (`guide`) | bashy | B2, B3 | Each reaches its stated level with dated evidence |
| B7 | Vendor leftovers: MCP config writers for agy and Muse CLI, agy recipe, one endpoint spelling, refresh `bashy/docs/mcp-server.md`, Gemini and Spark live re-check after train 779 | bashy | none | `install-agent` tests; catalog levels updated |
| B8 | Acceptance: a fake vendor client connects, finds, adds and calls an app; `bashy apps check` on three systems; monthly re-check | bashy, gate host | B4, B6 | The fleet scenario passes; stretch: the inline card assertion `a6bf3dddfb40` |

Adopted todos (linked, not duplicated): `c6e9e10f1067`, `c0bc18a82028`,
`c5ca9e3369d5`, `a6bf3dddfb40`. Related, left in backlog: `0fbc6e9efdf8`,
`fba8f4796ded`, `48bf7ee5df76`, `5cd6e365ecb6`, `8d4a91d1c1b5`.

## Non-goals

Running apps for a person with no machine. Marketplace listings
(`3df13882b716`). Vendor mobile apps (`3a958d1596b8`). The inbound webhook
decision (`cd9d0870e0a2`), which gates the WhatsApp business interface. Cards
built by hand per app. Duet and Meta AI, which wait on their vendors. Any
release or deploy: hosted changes ship with the next release train.

## Order

B1, then B2. Then B3, B4 and B5 in parallel. Then B6. B7 runs alongside. B8
last.

## Rules for every story

- Start on current heads; rebase before submitting; `bashy mod drift` clean.
- Standards only (MCP, OAuth, MCP Apps). No vendor-specific and no
  app-specific Go; differences are data.
- Glue in Bash# skill-scripts under `examples/`; data in YAML. If a story
  needs a change to core Go, stop and ask first.
- Consumer apps are `guide` unless their terms allow more; record the basis
  and sources.
- Windows native first; the same behavior on all three systems.
- Unit tests on the branch. No full suites or builds on the dev box. The
  end-to-end run happens once, on the gate host, with fakes, in minutes.
- Public repository rules: hosts by role; no hosted internals.

## Owners, hosts, budget

Conductor plans, reviews and merges. Workers: the Meta and OpenAI coding
agents by default. Tests: the gate host for the end-to-end run; the Windows
host for native parity. Budget: no paid vendor runs without owner approval.

## Risks and rollback

- Vendor assistants cache tool lists: the member-host route avoids changing
  the list.
- Terms limits on consumer apps: levels are stated honestly; `guide` is the
  floor.
- B3 may need core Go: split it into its own follow-up if so.
- Rollback: each piece is an added example, data file or gateway tool.
  Removing the default registration restores today's behavior.
