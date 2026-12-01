---
id: 761a88b38445
kind: feature
title: 'Hosted agents in the fleet view: derived presence of each member''s connected vendor agents'
seq: 3402
status: todo
priority: p2
labels:
    - vendor-gateway
    - fleet
    - hosted-agents
reporter: claude-opus5.5
created: 2026-12-01T06:23:23.584702Z
---

Follow-up to Sprint 767. A conductor needs to see which hosted agents are reachable before handing them work, as it sees CLI agents in bashy agent list today.
Scope: derive, never register: each connected vendor agent appears from gateway activity as member + client (OAuth client name) + last call + open claims, e.g. "O · dots · last seen 4 min ago · 1 claim". Shown in bashy agent list (a section or --hosted) and the presence used by @NAME and rooms; --json. No roster row, no tool YAML per vendor; an agent unseen for a configurable window shows as idle, and revoking the member's connector removes it. Reuse the existing presence derivation used for assigned agents; record what it extends.
Acceptance: unit tests with fake gateway activity: two clients of one member and one of another appear with correct last-seen and claim counts; revoke removes the entry; a member outside the caller's circle is not listed.

Design: docs/design-agent-ui-portal.md (hosted agents as fleet members; tools through agent UIs). Rules: standards only (MCP, OAuth, MCP Apps), no vendor-specific code, vendor differences are configuration; one agent model (assigned agents carry their member identity, never a roster row); reuse before adding (name the existing verb or record you extend); start every story on current heads (CLAUDE.md); root cause before any fix; unit tests per story, one sealed e2e with fakes on the gate host. Commit trailers Sprint: #<the sprint that takes this up>, Story: #<seq>, Story-ID: <id>, Agent: <your agent name>. Public repo: no host names, addresses, home paths, personal names, account ids or credentials; hosted-repository internals stay out.
