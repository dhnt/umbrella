---
id: 0fbc6e9efdf8
kind: feature
title: 'Tools as a service through vendor agent UIs: offered tools callable and their outputs usable in cards and links'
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
