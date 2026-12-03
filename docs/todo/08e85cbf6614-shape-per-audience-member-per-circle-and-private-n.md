---
id: 08e85cbf6614
kind: feature
title: 'Shape per audience: member (per circle) and private niwota pages, not just public; business demo of sector/region/consumer-group variants; viewers only ever see their own circle''s variant'
seq: 3519
status: wontfix
priority: p1
labels:
    - hosted
created: 2026-12-03T20:51:22.291445Z
sprint: 782
sprint_id: 757454c9-e7d2-5d7c-8e41-6b6ad38a03a9
sprint_title: 'Social parity: the user''s agent does every niwota.info operation through the bashy CLI or MCP; niwota.info landing page'
closed: 2026-12-03T20:59:31.975894Z
---

Merged into T3 (60e1fbfb9acf) by the owner's triage of Sprint 782 on 2026-12-03; closed here, tracked there.

Owner 2026-12-03: extend the shapeable profile page (60e1fbfb, 782 S9) beyond the public page to member and private pages, to show the capability: "business needs a similar feature to target different sectors, geography or consumer groups". One person or one business shapes a different page per audience, with each audience seeing only its own.

Builds on what exists: the profile's visibility (private|members|public) and per-circle cards (Sprint 777: the profile is the contact book; a member's circle decides which card they see). An audience = a circle: owner-defined, e.g. "family", "clients-eu", "retail", "partners".

Scope:
- Shape a page per audience: the public page (S9), a page per circle (members see the variant for their circle), and a private page (the owner only: a draft and preview space that nobody else ever sees). Same flow per variant: wish, candidate, preview as that audience, owner approves, live, undo.
- The agent previews as the audience ("show me what clients-eu sees") before approval, so the owner approves exactly what each audience gets.
- Business framing in the demo: one business profile with two or three audience variants (e.g. a sector, a region, a consumer group), each with its own message and layout, using only the card fields of that circle.
- Agent-first: every operation is a bashy CLI verb and a typed MCP tool (outpost and /mcp/shape); the owner only approves (c37e3e8b rule).

Safety (must hold):
- A viewer only ever gets the variant of the circle their signed membership puts them in. Others get the public variant if the profile is public, else the identical 404. Never another circle's variant, never the private one.
- No shared caching across viewers for member variants (per-viewer responses, private no-store).
- Thin hub as in S9: each variant is the owner's artifact on their host or own storage, referenced by URL plus digest per variant; cloudbox stores no content.
- A circle with no shaped variant falls back to that circle's default card rendering.

Accept: an A/O/C sandbox e2e. C shapes public, "clients" and private variants. O (in "clients") sees the clients variant, A (no circle) sees public, an anonymous visitor sees public, and with visibility members-only, A and anonymous get the identical 404. Nobody but C sees the private variant. Preview-as-audience shows exactly the approved result. The same journey runs through the MCP tools. A scripted business demo goes in the delivery note (claim only what ships). Live check on the train after S9: the owner shapes one member variant and one public variant.

Sequence: after S9 (its MVP ships first); the same sprint.
