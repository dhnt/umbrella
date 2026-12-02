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
