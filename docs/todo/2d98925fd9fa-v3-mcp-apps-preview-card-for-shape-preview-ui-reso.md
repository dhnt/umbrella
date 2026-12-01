---
id: 2d98925fd9fa
kind: feature
title: 'V3: MCP Apps preview card for shape_preview (ui:// resource, text fallback)'
seq: 3392
status: todo
priority: p2
labels:
    - vendor-gateway
    - software-shaping
reporter: claude-opus5.5
created: 2026-12-01T05:02:12.959166Z
sprint: 767
sprint_id: 4c0e3cf7-4b86-59d3-ae49-0c077e352ddf
sprint_title: 'Vendor agent UIs to shapeware: typed shape tools, MCP Apps preview, CIMD, skill package, live vendor acceptance'
---

Problem: MCP Apps (official MCP extension, rendered by Claude web/desktop/mobile/Cowork, ChatGPT, VS Code, Goose) lets a tool show interactive UI in the vendor chat. For shapeware the candidate preview is the product, but the gateway answers text only (docs/vendor-chat-gateway-mvp.md decision 6 deferred UI). Research of record: todo db637f3c8ca5 (ui:// resource, mime text/html;profile=mcp-app, sandboxed iframe, mobile renders inline only).
Scope: shape_preview (V2) returns _meta.ui.resourceUri ui://shape/<app>/<candidate>. The resource renders the candidate preview from the shaping site renderer with a diff and Approve / Undo buttons that call the tools through the standard ui/ messages only (no vendor-specific extras). The card is a request; the cloud-side digest-bound approval stays authoritative. Text fallback carries the same information and stays the default. Inline-card layout (mobile). Suite web UI rules: shared chrome, own palette. Needs the owner ruling to lift decision 6 for the preview card only.
Acceptance: an MCP Apps host-harness test renders the card from a fake candidate and its Approve button produces a shape_approve call; text-only client output unchanged. Live render in Claude and ChatGPT is a train item.

Spec: docs/sprint-767-master-execution-plan.md (Sprint 767, backlog: owner review before start). Rules: bashy is all you need; start every story on current heads (CLAUDE.md); root cause before any fix; unit tests per story, one fleet-mirror e2e on the gate host, live vendor checks are operator/train items. Commit trailers Sprint: #767, Story: #<seq>, Story-ID: <id>, Agent: <your agent name>. Public repo: no host names, addresses, home paths, personal names, account ids or credentials; hosted-repository internals stay out.
