---
id: 41bb56dd2737
kind: feature
title: 'V2: typed shapeware tools on the vendor gateway (shape_list/show/diff/wish/preview/verify/approve/undo) with vendor attribution'
seq: 3391
status: done
priority: p1
labels:
    - vendor-gateway
    - software-shaping
reporter: claude-opus5.5
created: 2026-12-01T05:02:12.654794Z
assignee: claude-fable5.2
sprint: 767
sprint_id: 4c0e3cf7-4b86-59d3-ae49-0c077e352ddf
sprint_title: 'Vendor agent UIs to shapeware: typed shape tools, MCP Apps preview, CIMD, skill package, live vendor acceptance'
closed: 2026-12-02T01:47:08.774085Z
closed_by: claude-opus5.5
---

Problem: vendor chat UIs (Claude, ChatGPT, Gemini, IDE agents) reach shaping on the master gateway only through the generic run tool with argv ["shape", ...]. Models do better with typed tools, and the shape ledger does not record which vendor agent made a change. Per-subcommand effects already ship (todo 1d91d26edc7c), so this story adds no new gating.
Scope: expose typed shape_* tools on the gateway tool list, forwarded on the existing sync/pull router with host and app arguments. Reuse the site MCP shape handlers (bashy internal/agentos/mcp_site.go) and yoke pkg/shape; no second shape implementation. Effects: show/diff/list/preview/verify read; wish spend (budget-admitted under the owner cap); approve/activate/undo keep the digest-bound approval. Member tier and shape scope come from the relationship stamp as on site MCP. Each call records the calling client (OAuth client name) in the shape ledger.
Acceptance: fleet-mirror scenario with a fake MCP client: OAuth, then shape_show with no approval, shape_wish within the cap, shape_approve raises the digest approval; a member without shape scope is refused; the ledger shows the client attribution. Existing run/approve shaping walkthrough stays green.

Spec: docs/sprint-767-master-execution-plan.md (Sprint 767, backlog: owner review before start). Rules: bashy is all you need; start every story on current heads (CLAUDE.md); root cause before any fix; unit tests per story, one fleet-mirror e2e on the gate host, live vendor checks are operator/train items. Commit trailers Sprint: #767, Story: #<seq>, Story-ID: <id>, Agent: <your agent name>. Public repo: no host names, addresses, home paths, personal names, account ids or credentials; hosted-repository internals stay out.

## Refresh and land, KISS (conductor, owner 2026-12-01: full fleet; the demo workflow works first)

Prior work preserved on branches: cloudbox `s767-v2-typed-shape` (3 commits), bashy and yoke
`s767-v2-typed-shape-tools`. Bring it onto current heads: cloudbox `origin/dev` (conflicts with K5
`next_steps` in hub/internal/handlers/gateway_mcp.go and its test: keep both tool sets), yoke `main`, bashy
`main` (bashy is frozen until the rc.42 tag: prepare the rebased bashy branch, do not push to main; the
conductor merges it after the tag). Rebase only if trivial; otherwise redo from the old diff. Scope stays
the typed shape tools with text preview; cards are V3, later. Hub tests on the gate host (Linux). Report
branch heads per repo.

## Landed (conductor, 2026-12-01)

Hosted: merged with the other demo piece on `dev` at 7c0a9ff (V2 1168d0f, V7 7c0a9ff; two additive conflicts in
the gateway constructor and the tool-count test, both sides kept). Gate host fresh run on 7c0a9ff: go vet clean;
internal/handlers, internal/api, internal/server pass (handlers with Node 22; the three feed JS cross-checks fail
on Node 18 on dev too: venue, recorded as its own todo). yoke: main fast-forwarded to 4d839521. bashy (4a99d9d3, db7fb9ba) waits for the rc.42 tag. Live use follows the next cloudbox release train.
## Delivery evidence: refreshed onto current heads (2026-12-01, claude-fable5.2)

Contract: `docs/vendor-chat-gateway-mvp.md`, "Typed shape tools (Sprint 767 V2)".

The preserved work was rebased, not redone: yoke was clean, bashy conflicted only in its dependency
pins, and the hosted gateway conflicted only where the K5 `next_steps` tool was added beside the same
lines. Both tool sets are kept, and the hosted half now reuses the client-name lookup K5 already
landed instead of adding its own. The earlier branches are untouched; the refreshed work is on new
branches, so no published history was rewritten.

| Part | Candidate | Branch | Base |
|---|---|---|---|
| yoke: tool table, MCP policy hook, pull conductor's typed gate, ledger clients | `4d839521` | `s767-v2-typed-shape-r2` | `main` `4f89e450` |
| bashy: typed tools on `bashy mcp serve --outpost`, pinned to yoke `4d839521` | `db7fb9ba` | `s767-v2-typed-shape-r2` | `main` `85e515a4` |
| master: tool list, client name, routing rule, scenario | `28d41ea` | private candidate branch `s767-v2-typed-shape-r2` | hosted `dev` `7bfbd2e` |

Nothing is on a default branch. yoke is a fast-forward of `main`. bashy `main` moved to `1839c5e8`
(release notes only, two documentation files) after the gate; the candidate was left at the gated
commit and merges cleanly after the rc.42 tag.

Gate host (Linux, go1.27.4 linux/amd64), fresh runs on the exact candidates, one claimed lane.

- **Acceptance scenario** (hosted `28d41ea`): the fleet-mirror scenario with a fake MCP client passes
  alone and inside its package: OAuth, `shape_show` with no approval, `shape_wish` with no approval,
  `shape_approve` raising the digest approval, a member without shape scope refused, the client named
  on every host call and recorded change. The tool-list test counts the host tools, `next_steps`, the
  typed shape tools and the desktop tools together, and the `next_steps` tests pass beside it.
- **Host side, real code** (bashy `db7fb9ba`, standalone module graph): build and vet pass;
  `TestGatewayShapeToolsListed`, `TestGatewayShapeTierAndGate` (owner, member with shape scope, member
  without, account, no relationship stamp), `TestGatewayShapeRouteRules` and
  `TestGatewayShapeLedgerNamesClient` pass; the wider `internal/agentos` selection
  (`Gateway|Shape|MCP|Mcp|Site|SrcPins|SkillHelp|CommandDoc`) passes.
- **yoke `4d839521`** (standalone module graph): vet passes; `mcp`, `pkg/shape/...`, `pkg/webconsole`,
  `pkg/ask` and the weave gateway, directive and typed tests pass, including
  `TestGatewayPlainShapeRunKeepsVerbGate` (the existing run/approve walkthrough keeps its gate).
- **Regression guard** (hosted `28d41ea`): vet and the full handlers, api and middleware packages
  pass, which include the Sprint 646 gateway, router and OAuth tests; the whole hub builds with and
  without the satellite build tag.

Failures seen, both present at the base and left as they are:

- yoke `pkg/atlas` `TestCensusCoversEveryPackage`: `pkg/decision`, `pkg/offer` and `pkg/sharedfiles`
  have no census entry. The same three names fail at `main` `4f89e450` in the same lane.
- Hosted handlers test binary under the satellite build tag does not compile: a test file added on
  `dev` by an earlier sprint uses a helper that is excluded under that tag. This story touches neither
  file. Test defect on `dev`, to be tracked there.

Not done, and why:

- The host end of the acceptance scenario is a fake that follows the contract. The full Sprint 646
  fleet e2e with a real outpost behind the real master was not run for this refresh; V8 owns that run.
- The full bashy `internal/agentos` package was not re-run; the earlier run recorded its pre-existing
  failures.
- Merging: yoke to `main`, the hosted branch to `dev`, and bashy after the rc.42 tag are the
  conductor's steps. Live vendor checks are train items.
