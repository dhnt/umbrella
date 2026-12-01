# Sprint 767 plan: vendor agent UIs to shapeware

Status: backlog, planning only (filed 2026-11-30). Owner review before any story starts.

## Goal

Any vendor's agentic tool UI can connect to the stack and use bashy, shapeware first. The vendor UIs
include:

- Claude web, desktop, mobile, Cowork and Duet;
- ChatGPT and dots;
- Gemini and Spark;
- Meta;
- IDE agents such as VS Code Copilot, Cursor and Goose.

We are the service the vendor's agent calls. We do not drive vendor agents: none of the always-on
vendor agents has an official inbound API, and unofficial bridges are out of scope.

## What already ships (Sprint 646, docs/vendor-chat-gateway-mvp.md)

- One public MCP front door: Streamable HTTP, OAuth 2.1 with PKCE, dynamic client registration and
  protected-resource metadata.
- Gateway tools `hosts, run, delegate, task, reply, approve, cancel`.
- A sync or pull route to the user's hosts, with digest-bound approval. The hosted route serves
  users who have no outpost.
- Client guides: docs/client-setup-claude.md, client-setup-chatgpt-work.md, client-setup-gemini.md.
- Per-site `/mcp` with typed, tiered `shape_*` tools (bashy `internal/agentos/mcp_site.go`).
- Per-subcommand atlas effects (todo 1d91d26edc7c), so read-only shape subcommands already run
  without approval.

## Gaps this sprint closes

1. No vendor has signed in live yet (todo 3fc5f21fac12).
2. Shaping on the gateway goes only through `run ["shape", ...]`. There are no typed tools, and no
   vendor attribution in the shape ledger.
3. There is no in-chat UI. MCP Apps is the cross-vendor standard; decision 6 of the gateway MVP
   deferred it.
4. There is no Client ID Metadata Documents support, which the MCP spec revision of 2026-07-28 now
   prefers over dynamic client registration.
5. There is no portable package for discovery. Agent Skills and Agent Plugins 1.0 are supported across
   vendors.

## Stories

| ID | Todo | Title | Kind | Depends on | Acceptance (summary) |
|---|---|---|---|---|---|
| V1 | 3fc5f21fac12 (#377) | Live vendor-chat acceptance, plus an always-on agent check | test | owner accounts | Claude, ChatGPT and Gemini each: add the connector, complete consent, call a read tool and a gated tool, resume from a second client. Check whether dots, Duet or Spark sessions see the host account's connector. Record evidence without tokens. Every gap becomes a story with its root cause recorded |
| V2 | 41bb56dd2737 (#3391) | Typed shapeware tools on the gateway, with vendor attribution | feature | V1 baseline | `shape_list/show/diff/wish/preview/verify/approve/undo` on the existing router. They reuse the site MCP shape handlers. Reads run without approval, wish is budget-admitted, approve and undo keep the digest approval. The shape ledger records the client. The fleet-mirror scenario is green |
| V3 | 2d98925fd9fa (#3392) | MCP Apps preview card for shape_preview | feature | V2, owner ruling on decision 6 | A `ui://` card with the preview, a diff and Approve/Undo buttons, using only standard `ui/` messages. Text fallback stays the default. A host-harness test renders the card and the button calls shape_approve |
| V4 | 57160913bb32 (#3393) | Client ID Metadata Documents on the gateway authorization server | feature | - | A client using only CIMD completes the flow. A mismatched client is refused. Dynamic client registration still passes. Implemented in the hosted repository; this doc covers the public wire contract only |
| V5 | ce1562aa9a52 (#3394) | bashy-shapeware skill, plugin manifest and connect-any-vendor runbook | feature | V2 | The skill and manifest validate. A Bash# probe passes against the fleet-mirror gateway. Directory listings are made only on explicit owner approval, one at a time |

## Order

- V1 first: it is the baseline before anything changes, and it is run by the owner.
- V4 can run in parallel with V2.
- V3 and V5 follow V2.

## Not in the MVP

- Calling vendor agents outward. herald covers A2A as data, and `commands add` covers REST, whenever a
  vendor publishes an official API.
- Meta AI. It has no custom connectors; mobile and Meta qualification stays on todo 3a958d1596b8.
- MCP Apps cards beyond the shape preview, such as an approval card or a task board.
- An always-on personal agent of our own. That is a separate future plan.
- go-sdk 2026-07-28 interop (todo 65e122506d13). It is blocked upstream.

## Verification

- Unit tests run per story.
- One fleet-mirror end-to-end run on the gate host for the sprint, using a fake MCP client and a fake
  MCP Apps host. It should finish in minutes.
- Live vendor renders and sign-ins are owner-run release-train items, not sprint acceptance.
