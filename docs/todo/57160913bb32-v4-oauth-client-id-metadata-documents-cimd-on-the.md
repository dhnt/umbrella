---
id: 57160913bb32
kind: feature
title: 'V4: OAuth Client ID Metadata Documents (CIMD) on the gateway authorization server'
seq: 3393
status: todo
priority: p2
labels:
    - vendor-gateway
    - software-shaping
reporter: claude-opus5.5
created: 2026-12-01T05:02:13.271384Z
sprint: 767
sprint_id: 4c0e3cf7-4b86-59d3-ae49-0c077e352ddf
sprint_title: 'Vendor agent UIs to shapeware: typed shape tools, MCP Apps preview, CIMD, skill package, live vendor acceptance'
---

Problem: the MCP authorization spec 2026-07-28 prefers Client ID Metadata Documents and deprecates dynamic client registration; newer vendor clients may register only that way, and Gemini DCR acceptance is still an open live check. The gateway authorization server supports DCR only (CIMD was a stated non-goal of todo 65e122506d13).
Scope (wire contract; implementation lives in the hosted repository): accept an HTTPS client_id URL, fetch and validate its metadata document (client_id equals the URL, redirect_uris match, size/time limits, cached), advertise client_id_metadata_document_supported: true in the authorization server metadata. DCR stays for older clients.
Acceptance: a fake client using only CIMD completes the authorization-code + PKCE flow and calls tools/list; a mismatched client_id or redirect is refused; DCR client still passes; fleet-mirror scenario green.

Spec: docs/sprint-767-master-execution-plan.md (Sprint 767, backlog: owner review before start). Rules: bashy is all you need; start every story on current heads (CLAUDE.md); root cause before any fix; unit tests per story, one fleet-mirror e2e on the gate host, live vendor checks are operator/train items. Commit trailers Sprint: #767, Story: #<seq>, Story-ID: <id>, Agent: <your agent name>. Public repo: no host names, addresses, home paths, personal names, account ids or credentials; hosted-repository internals stay out.
