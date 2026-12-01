# Sprint 767 plan: one world, a mesh of vendor agent UIs on cloudbox/bashy

Status: backlog. Filed 2026-11-30, then widened the same day by owner rulings. The card still needs a
manager before it starts.

## Goal

The goal is the one-world vision of bashy. A mesh of vendor agentic UIs uses cloudbox/bashy as its
backing service. The UIs include Claude (also Cowork and Duet), ChatGPT (also dots), Gemini (also
Spark), and IDE agents such as VS Code Copilot, Cursor and Goose.

From any of those UIs, a member can:

- shape apps;
- chat and collaborate in shared rooms;
- open and group-shape the productivity and collaboration apps shared with them.

Members of one circle can each sit in a different vendor's UI and still work together.

We are the service that vendor agents call; we never drive them. None of the always-on vendor agents
has an official inbound API, and unofficial bridges are out of scope. A vendor UI that signs in with
OAuth becomes that member's **assigned agent**. It carries the member's exact identity, with a
client attribution added, under the existing one agent model. It is never a roster row.

## Owner rulings (2026-11-30)

1. The owner runs V1, the live acceptance, from their own vendor accounts.
2. Decision 6 of docs/vendor-chat-gateway-mvp.md is lifted. In-chat UI (MCP Apps) is supported
   wherever the host renders it, not only for the shape preview. The text fallback stays the default.
3. Scope widened from shapeware alone to chat, collaboration, group shaping and productivity apps.

## What already ships, and is reused

- **The Sprint 646 gateway** (docs/vendor-chat-gateway-mvp.md):
  - one public MCP front door with OAuth 2.1, PKCE, dynamic client registration and
    protected-resource metadata;
  - the tools `hosts, run, delegate, task, reply, approve, cancel`;
  - a sync or pull route with digest-bound approval, plus the hosted route;
  - client guides for Claude, ChatGPT and Gemini.
- **Per-site `/mcp`** with tiered `shape_*` tools (bashy `internal/agentos/mcp_site.go`), and
  per-subcommand atlas effects (todo 1d91d26edc7c).
- **Group shaping** (Sprints 684 and 685, docs/group-shaping-coverage-matrix.md):
  - the desk kit revision store, used by page, notepad and session;
  - one group model, the hosting app's audience;
  - `@NAME` addressing;
  - `bashy meet` rooms (brief, ask, dm, invite, observe).
- **The one share list**, `outpost apps share`. An app is a tool with a UI.

## Stories

The split, and why: each story is one generic mechanism on the existing router. There is never a
story per app or per vendor.

| ID | Todo | Title | Depends on | Acceptance (summary) |
|---|---|---|---|---|
| V1 | 3fc5f21fac12 (#377), owner | Live vendor acceptance and mesh baseline | owner accounts | Claude, ChatGPT and Gemini each: add the connector, consent, make a read call, make a gated call, and resume from a second client. Check that dots, Duet and Spark sessions see their account's connector. Check that two vendor UIs, signed in as two members, see the same room and app. Evidence is recorded without tokens |
| V2 | 41bb56dd2737 (#3391) | Typed `shape_*` tools on the gateway, with vendor attribution | V1 baseline | Reuses the site MCP shape handlers. Reads run with no approval, wish is budget-admitted, approve and undo keep the digest approval. The ledger records the client |
| V3 | 2d98925fd9fa (#3392) | In-chat UI card framework (MCP Apps), first card: shape preview | V2 | One `ui://` template with shared chrome and standard `ui/` messages only. The text fallback is built from the same payload and works inline on mobile |
| V4 | 57160913bb32 (#3393) | Client ID Metadata Documents on the gateway authorization server | - | A client using only CIMD completes the flow. A mismatched client is refused. Dynamic client registration still passes. Built in the hosted repository; this sprint records the public wire contract only |
| V5 | ce1562aa9a52 (#3394) | bashy-shapeware skill, plugin manifest and connect-any-vendor probe | V2 | The skill and manifest validate and the probe passes. Each directory listing needs explicit owner approval |
| V6 | e57b504c7e07 (#3395) | Shared rooms on the gateway: `room_list/brief/read/post/ask/join` | V2 | Two fake clients who are members of one circle chat with `@mentions`. A non-member is refused. Each transcript entry carries the member and the client. A room card on V3 |
| V7 | 9d446be71df3 (#3396) | Shared apps on the gateway: `apps_list`, `app_open` (app card), `app_call` | V2, V3 | Only shared apps are listed. The Notepad card renders. Two clients co-edit, then undo. An unshared app is refused |
| V8 | dce5e16afa36 (#3397) | One-world e2e: cross-vendor group shaping | V2, V3, V6, V7 (V4 if delivered) | Three fake vendor clients plus one Klatch member. Room chat, then wish, preview, approve and undo on a shared app. Full attribution. A member of another circle is refused. Runs in minutes |

## Order

1. V1 (owner) is the baseline before anything changes.
2. V2 and V4 run in parallel.
3. Next V3, V5 and V6.
4. Then V7.
5. Finally V8.

## Not in the MVP

- Calling vendor agents outward. herald covers A2A and `commands add` covers REST, both as data, once a
  vendor publishes an official API.
- Push into vendor UIs. `room_brief` and the existing notify path are the pull answer.
- Meta AI. It has no custom connectors; it stays on todo 3a958d1596b8.
- Per-app adapters, and live merge beyond whiteboard.
- An always-on personal agent of our own (the AIC), which is a separate future plan.
- go-sdk 2026-07-28 interop (todo 65e122506d13), which is blocked upstream.

## Verification

- Unit tests run per story.
- V8 is the sprint's single fleet-mirror e2e on the gate host, using fake MCP clients and a fake
  MCP Apps host. It should finish in minutes.
- The Sprint 646 gateway scenario stays green.
- Live vendor sign-ins and card renders are run by the owner as release-train items, not sprint
  acceptance.
