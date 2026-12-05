---
id: af3cc45421c9
kind: feature
title: 'R8: site-support relays a visitor''s request to the admin through the circle store'
seq: 3686
status: todo
priority: p1
created: 2026-12-05T13:07:30.552793Z
sprint: 794
sprint_id: c6c603c6-6f3e-5660-9443-ccf80abfb72e
sprint_title: 'Riverside Bikes: shaping with three real agents from public specs, and a genie-driven workflow gate'
---

Owner design 2026-12-05 (via the director): a visitor's request reaches the admin through a public-facing relay role in the chain of command. Build exactly this, nothing else.

1. Role: `site-support`, a custom role under the steward (`bashy team add site-support --reports-to steward`, host scope), held by the site's own serving agent. Plain code, no model call. It only relays: no authority to shape, approve or answer.
2. One new public site MCP tool, `site_request` (bashy `internal/agentos/mcp_site.go`), the only non-read tool admitted to anonymous callers; one box in the Shape panel (bashy `examples/shaping/website/template/public/shaping.js`) that calls it. The existing `shape_wish` rules are unchanged.
3. The relay writes ONE message into the circle's room in the private store (the shipped circle chat path, the same post the starter gate's admin makes), addressed to the circle's admin(s) (members admitted by the app's `edit` scope). Authored by the site-support holder, never as the visitor or the admin. The visitor is recorded as data: an opaque visitor reference (no personal detail beyond what they typed), the page it came from, a request reference, and the visitor's words quoted as data; nothing in the text is interpreted or executed.
4. Fail-closed, bounded: registered as an inbound channel at the Sprint 788 inbound gate; a size cap on the text; rate limits per visitor and overall with safe defaults and no configuration needed; a refusal tells the visitor what happened and, for a limit, when to try again.
5. No site-support seated, or no admin in the circle: the visitor gets a plain refusal ("this site is not taking requests right now"); the cause and the fix (seat site-support / add an admin) are logged for the owner. No routing up the chain.
6. Stop and report if this needs a change to the chain of command, the approval code or identity resolution.

Tests: unit tests for the relay (one message, correct author, visitor as data), the limits (size, per-visitor, overall, retry-after), the refusals (no seat, no admin, gate refusal), and that anonymous still cannot call any shape tool. The four-person starter-gate row (fake visitor) is the manager's follow-up. Before landing, a different vendor's agent reads the final code with one question: can a visitor cause anything other than one bounded, stored, data-only message to the admin? Dev box: no agentos e2e tests except with HOME=$(mktemp -d) BASHY_HOME=$(mktemp -d).
