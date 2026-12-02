---
id: 2d98925fd9fa
kind: feature
title: 'V3: in-chat UI card framework (MCP Apps ui://, text fallback), first card: shape preview'
seq: 3392
status: done
priority: p1
labels:
    - vendor-gateway
    - software-shaping
reporter: claude-opus5.5
created: 2026-12-01T05:02:12.959166Z
weave: 66
assignee: claude-sonnet5.5
sprint: 767
sprint_id: 4c0e3cf7-4b86-59d3-ae49-0c077e352ddf
sprint_title: 'Vendor agent UIs to shapeware: typed shape tools, MCP Apps preview, CIMD, skill package, live vendor acceptance'
closed: 2026-12-02T09:53:25.73682Z
closed_by: claude-opus5.5
---

Problem: MCP Apps (official MCP extension, rendered by Claude web/desktop/mobile/Cowork, ChatGPT, VS Code, Goose) lets a tool show interactive UI in the vendor chat. For shapeware the candidate preview is the product, but the gateway answers text only (docs/vendor-chat-gateway-mvp.md decision 6 deferred UI). Research of record: todo db637f3c8ca5 (ui:// resource, mime text/html;profile=mcp-app, sandboxed iframe, mobile renders inline only).
Scope: shape_preview (V2) returns _meta.ui.resourceUri ui://shape/<app>/<candidate>. The resource renders the candidate preview from the shaping site renderer with a diff and Approve / Undo buttons that call the tools through the standard ui/ messages only (no vendor-specific extras). The card is a request; the cloud-side digest-bound approval stays authoritative. Text fallback carries the same information and stays the default. Inline-card layout (mobile). Suite web UI rules: shared chrome, own palette. Needs the owner ruling to lift decision 6 for the preview card only.
Acceptance: an MCP Apps host-harness test renders the card from a fake candidate and its Approve button produces a shape_approve call; text-only client output unchanged. Live render in Claude and ChatGPT is a train item.

Spec: docs/sprint-767-master-execution-plan.md (Sprint 767, backlog: owner review before start). Rules: bashy is all you need; start every story on current heads (CLAUDE.md); root cause before any fix; unit tests per story, one fleet-mirror e2e on the gate host, live vendor checks are operator/train items. Commit trailers Sprint: #767, Story: #<seq>, Story-ID: <id>, Agent: <your agent name>. Public repo: no host names, addresses, home paths, personal names, account ids or credentials; hosted-repository internals stay out.

Owner ruling 2026-11-30: decision 6 of docs/vendor-chat-gateway-mvp.md is lifted. In-chat UI is supported wherever the host renders MCP Apps, not only for the shape preview. Widened scope: one generic card framework (ui:// resource template, mime text/html;profile=mcp-app, shared chrome and palette, standard ui/ messages only, inline layout for mobile, a text fallback generated from the same payload) with the shape preview as its first card. V6 (room thread card) and V7 (shared app card) reuse it; no per-card renderer stack. Acceptance adds: the framework test renders any card from its payload and its text fallback carries the same fields.

codex-gpt6.2-astra rejected story 2d98925f: Run 66 review: defer initialized and card actions until the matching successful ui/initialize response, ignore non-parent messages, handle failures and test delayed/refused initialization. Correct attribution on unpublished producer. V2 gateway wiring remains separate.

## Sweep review (2026-12-02): rework still owed

Branch `s767-v3-mcpcard` tip f2a2eea9 is the commit the run-66 review rejected; none of its points are
addressed: `template.html` posts `ui/notifications/initialized` immediately after `ui/initialize` and
posts to `*` without checking `event.source === window.parent`. Rework, on current bashy main (rebase):
1. Send `initialized` and enable card actions only after the matching successful `ui/initialize`
   response; on error or timeout show the text fallback with actions disabled.
2. Accept messages only from `window.parent`; ignore others; handle JSON and transport failures.
3. Tests for delayed, refused and failed initialization and for a non-parent message.
4. Correct the producer attribution in the commit trailers. Gateway wiring stays separate (V2 follow-up).
V10 (f6075e9f) reuses this package and is re-reviewed after V3 lands.
