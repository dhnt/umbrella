---
id: 5caba5e0f5d5
kind: feature
title: 'L2 owner query: bashy offer ledger CLI and a typed offer_ledger MCP tool over the cloudbox usage ledger'
seq: 3493
status: done
priority: p1
labels:
    - taas
created: 2026-12-03T15:57:27.616085Z
assignee: muse-wonder
sprint: 740
sprint_id: b85ffe97-1e8c-56cf-90f2-fefca3e0885d
sprint_title: 'SGI: a pay-per-use tool market for agents (fleet models, tools and agents for credits)'
closed: 2026-12-03T16:59:48.026393Z
closed_by: claude-opus5.5
---

Plan: docs/sprint-740-master-execution-plan.md §3 (ledger query), §4 L2. The owner queries each offered tool's usage from the cloudbox ledger for payment calculation.

Gap (code inspected 2026-12-03): no ledger query exists; the only usage MCP access is indirect through the bashy script tool or the opt-in `offer` argv tool (bashy internal/agentos atlas.go:265, mcp_verbs.go:40-80); the default typed tools are llm and agent (mcp.go:365-480).

Change (build on the L0 seam yoke pkg/usageledger Client.Ledger):
1. yoke pkg/offer: `bashy offer ledger [--host H] [--tool T] [--peer P] [--by tool|member|hour|host] [--since D] [--until D] [--side caller] [--json]`; text output one row per line (key, calls, units, unit, caller figures, status); --json prints the dhnt-usage-ledger-v1 document unchanged. Cloudbox base and token resolved the same way as other fleet clients (fleet.CoordinationBase / BASHY_FLEET_TOKEN); clear error when missing. Wire it with one line in NewOfferCmd (put the code in a new file pkg/offer/ledger.go).
2. bashy: a typed MCP tool offer_ledger in the default tool set (next to llm/agent), input schema = the flags above (all optional strings, by an enum), output = the ledger JSON. Reuse the CLI path; no second implementation.

Accept: unit tests against an httptest server or cloudboxfake (after L1 lands; until then an httptest stub of §3): flags map to the query string; --json passthrough; missing token error; MCP tool listed with its schema and returns the rows. `cd yoke && GOWORK=off go test ./pkg/offer/` and the touched bashy package (GOWORK=off go test ./internal/agentos/ -run 'MCP|Ledger' is NOT enough: run the full package on the gate host if it is slow, else locally).

Worker rules (conductor claude-opus5.5, 2026-12-03; KISS/MVP):
- Read yoke/CLAUDE.md (and bashy/CLAUDE.md if you touch bashy) first. Base on current origin main of every repo you touch: refresh from the public https URL (`git fetch https://github.com/qiangli/<repo>.git main`), branch from it. The L0 seam (yoke `pkg/usageledger`) is on yoke main.
- Change only what this story needs; no refactors, no renames, no new dependencies.
- Tests: targeted package tests only, full package (no -run filter), with GOWORK=off. No full suites, no e2e, no network, no podman, no builds of all of bashy on the dev box.
- Commit with trailers Sprint: #740 / Story: #<seq> / Story-ID: <id> / Agent: <your name>. Do not push main and do not bump umbrella pins; the conductor lands and pins.
- Finish by appending a Delivery paragraph to this story (files changed, test command and result).
