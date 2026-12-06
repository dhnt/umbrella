---
id: 0fbc6e9efdf8
kind: feature
title: 'Tools as a service directly via MCP in vendor agent UIs: each offer a native gateway tool, outputs as resource links, cards as enhancement'
seq: 3403
status: todo
priority: p1
labels:
    - taas
    - vendor-gateway
    - mcp-apps
reporter: claude-opus5.5
created: 2026-12-01T06:23:23.766698Z
---

Follow-up to Sprint 767 (after V3 cards and V7 apps). Owner direction 2026-11-30: all bashy tools (TaaS, Sprint 739) must work well from any vendor agent UI, through links in the embedded MCP Apps UI or another integrated experience.
Built on Sprint 739 (docs/sprint-739-report.md): each offer is a typed tool definition with digest and tags, served as an outpost-gated app (offer-NAME, folders as files-NAME); inputs and outputs by bashy:// reference; every call metered.
Scope, one generic path, no per-tool code: (1) offered tools the member may call appear to their vendor agent through the gateway with the typed schema from the offer definition (the V7 apps path: offers are gated apps); (2) outputs come back as references and render through the deep-work ladder: a generic artifact card chosen by media type (text, table, image, audio/video player, file list) loading bytes from the folder byte route with the single-use handoff code, then fullscreen, embedded, or ui/open-link; the model gets a summary and the link, not the bytes; (3) inputs: the card lets a member pick or upload a file into a designated folder and passes its bashy:// link; (4) metered usage of the call is shown on the card. Proof fish: speech-to-text on an audio file, a folder share of video outputs, and a one-shot llm call.
Acceptance: sealed e2e with fakes (extend tests/taas-e2e or the V8 scenario): a fake vendor client calls an offered tool through the gateway, receives a reference, and the MCP Apps test host renders the artifact card and plays/reads it from the byte route; an expired handoff code is refused; a member without the offer is refused; usage matches the door meter.

Design: docs/design-agent-ui-portal.md (hosted agents as fleet members; tools through agent UIs). Rules: standards only (MCP, OAuth, MCP Apps), no vendor-specific code, vendor differences are configuration; one agent model (assigned agents carry their member identity, never a roster row); reuse before adding (name the existing verb or record you extend); start every story on current heads (CLAUDE.md); root cause before any fix; unit tests per story, one sealed e2e with fakes on the gate host. Commit trailers Sprint: #<the sprint that takes this up>, Story: #<seq>, Story-ID: <id>, Agent: <your agent name>. Public repo: no host names, addresses, home paths, personal names, account ids or credentials; hosted-repository internals stay out.

Owner clarification 2026-11-30: TaaS must work DIRECTLY with vendor UIs via MCP, not only through apps or cards. Scope (1) is therefore: each offered tool the member may call is a first-class MCP tool on the gateway's tools/list, not reached through a generic app_call: name and description from the offer, inputSchema from the typed offer definition (Sprint 739 K2), annotations from its effects (read-only, destructive), tags carried in _meta; the list is filtered per member by the offer app's audience; when offers change the gateway sends notifications/tools/list_changed on the standard subscriptions/listen stream (MCP 2026-07-28), so a client that subscribes sees new offers without reconnecting. Results use standard MCP content: structuredContent for typed JSON, and resource_link entries for outputs (https byte-route URL with a single-use handoff code, media type, size, sha256), so a text-only client still gets a usable link. The artifact card (scope 2) is attached only as an enhancement via _meta.ui on hosts that render MCP Apps. Same code path for every offer; reuse the T2 remote-add typing that already feeds `bashy mcp tools`.
Acceptance adds: a fake MCP client with no MCP Apps support lists an offered tool with its typed schema, calls it, and receives structuredContent plus a working resource_link; adding an offer emits tools/list_changed to a subscribed client; a member outside the offer's audience does not see the tool in tools/list.

## Triage, 2026-12-04

Consistency with Sprint 788 (2026-12-04): who may call an offered tool, and metering of each call, are decided once at the Sprint 788 gate (T2, T9), identically for every tool. This item keeps only what is its own: each offer listed as a first-class tool to the member's vendor assistant with its typed schema, and outputs returned as references with a card where the surface supports one. It depends on Sprint 788 T2. Its two acceptance lines about refusal and metering are covered by Sprint 788 T8 and are not repeated here.

## Note, 2026-12-06

Sprint 788 was reduced on 2026-12-06: its T2 now only makes command-running tools owner-only, and its metering story (T9) is closed. Who may call an offered tool and the metering of each call therefore stay with the offer door that already does both; the two acceptance lines about refusal and metering return to this item.
