---
id: 411bf7cbd191
kind: bug
title: 'V16: anti-framing for ai.dhnt.io pages (frame-ancestors self, none for sign-in/consent), framing allowed in shaping mode for a developer id''s registered origins'
seq: 3409
status: assigned
priority: p0
labels:
    - vendor-gateway
    - shape-button
reporter: claude-opus5.5
created: 2026-12-01T10:07:50.192049Z
weave: 80
assignee: claude-fable5.2
sprint: 767
sprint_id: 4c0e3cf7-4b86-59d3-ae49-0c077e352ddf
sprint_title: 'One world: a mesh of vendor agent UIs on cloudbox/bashy for chat, collaboration and group shaping'
---

Owner ruling 2026-12-01. Security finding from the embedding check: ai.dhnt.io pages send no X-Frame-Options and no CSP frame-ancestors, so any site can frame them (clickjacking risk on sign-in, approve and console pages).

Scope (hosted plane; this story records the public wire contract only, implementation in the hosted repository, as with V4):
1. Default: every ai.dhnt.io page sends `Content-Security-Policy: frame-ancestors 'self'`. Sign-in, OAuth consent, approval and admin pages always send `frame-ancestors 'none'`, regardless of mode.
2. Shaping mode with a developer id: a developer (member with shaping rights) registers the origins allowed to frame their shaping session, for example their own tool or workbench. When a request carries a valid shaping session bound to that developer id, the page's frame-ancestors adds exactly those registered origins.
3. The V7 vendor MCP Apps sandbox origins are allowed for app and card views only, as configuration, never for sign-in or consent.
4. Both lists are configuration, not code.
5. Sign-in inside an allowed frame uses the existing single-use handoff code, never third-party cookies.

Acceptance:
- Unit tests for the header per page class and mode.
- A page framed by an unlisted origin is refused.
- A registered developer origin frames a shaping page only with a valid developer shaping session.
- Consent and approval pages are never frameable.
- The V8 e2e covers a refused frame and an allowed frame.
- Ships with the release train.
