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
exist or how to add them. The fix is one discovery skill-script with its
data file of sources and weights, one gateway route and one sign-in flow.
Alternatives rejected: a traditional app catalog as the method (owner ruling
2026-12-03: discovery on the fly is the method; only the most popular apps
ship as starters); a hand-built connector
per app (no end, and most consumer apps have no personal API); listing every
registered command natively on the gateway first (larger; kept as todo
`0fbc6e9efdf8`).

## Scope

| # | Story | Repository | Depends on | Acceptance |
|---|---|---|---|---|
| B1 | `bashy apps discover`: profile, search through the existing doors, deterministic rank with sourced evidence; agent-ready sites probed first (`site` route); a short `starters.yaml` for the most popular apps | bashy | none | Fake-door tests; fixed fixtures give a fixed ranking; two profiles rank differently; starters pass the schema test |
| B2 | `bashy apps suggest/add/build/shape/list/check`: add by route, or build a tool YAML or Bash# skill-script when no connector exists, then shape it | bashy | B1 | Unit tests with a fake `bashy` and a fake agent; a built tool passes its own test; nothing registers without approval |
| B3 | Browser sign-in (OAuth) for toolbox-attached MCP servers; tokens in `bashy secret` | bashy | none | A fake authorization server round trip; token refresh; no token in logs |
| B4 | Gateway: member-host `list_tools` and `run_tool`, and `apps_discover/apps_list/apps_add/apps_build` | bashy and the hosted service | B2 | Gateway unit tests; the hosted side is filed in its own store against the public contract |
| B5 | Guide: `next_steps`, skill text, kb page "add your apps from your assistant", kb as gateway tools | bashy | B2 | kb page passes the kb lint; adopts `c6e9e10f1067` |
| B6 | Proof by the rod: three written profiles discovered and ranked live; top candidates added or built until every route kind and one built-then-shaped tool are shown. Starters count; no other app is named in advance | bashy, gate host | B2, B3 | Three ranked reports with sources; one working app per route kind |
| B7 | Vendor leftovers: MCP config writers for agy and Muse CLI, agy recipe, one endpoint spelling, refresh `bashy/docs/mcp-server.md`, Gemini and Spark live re-check after train 779 | bashy | none | `install-agent` tests; catalog levels updated |
| B8 | Acceptance: a fake vendor client connects, discovers, adds, builds and calls an app; `bashy apps check` on three systems; monthly re-check | bashy, gate host | B4, B6 | The fleet scenario passes; stretch: the inline card assertion `a6bf3dddfb40` |

Adopted todos (linked, not duplicated): `c6e9e10f1067`, `c0bc18a82028`,
`c5ca9e3369d5`, `a6bf3dddfb40`, `930bdb1072d2`. Related, left in backlog: `0fbc6e9efdf8`,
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
  app-specific Go; differences are data. No app is named in code. Apps come from
  discovery; only the most popular ones are seeded, as starter data.
- Glue in Bash# skill-scripts under `examples/`; data in YAML. If a story
  needs a change to core Go, stop and ask first.
- Consumer apps are `guide` unless their terms allow more; record the basis
  and sources.
- Windows native first; the same behavior on all three systems.
- Unit tests on the branch. No full suites or builds on the dev box. The
  end-to-end run happens once, on the gate host, with fakes, in minutes.
- Public repository rules: hosts by role; no hosted internals.

## Safety bar (owner 2026-12-03: a good, safe, robust rod)

The section "Safety and robustness" in `design-portal-discovery.md` is
acceptance for B1, B2, B3 and B8, not guidance. B8 runs an adversarial pack
with fixtures: instruction text inside a search result and inside an API
reference; a lookalike package; a redirect to a private address; an oversize
response; a server that never answers; a built script that reaches an
undeclared host; a tool changed after approval. Each must be refused or
contained, with the reason in the output. Todo `930bdb1072d2` (per-call time
limit) is adopted.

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
