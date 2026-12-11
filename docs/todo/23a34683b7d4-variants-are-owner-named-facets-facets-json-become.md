---
id: 23a34683b7d4
kind: feature
title: 'Variants are owner-named facets: facets.json becomes a shared contract (dhnt.facets/v1) the owner''s console evaluates and stamps; shape-lint and conform check it; club is the reference'
seq: 4113
status: todo
priority: p2
created: 2026-12-11T19:23:30.133915Z
---

Owner, 2026-12-11: an app can come in variants (public, members-only, gold, silver, or any name the owner or developer chooses); the app shapes itself to the caller's identity as the owner's app knows it. Design left to the conductor. Spec: shapeware plan R11 (docs/plan-shapeware-facets-surfaces-runtime.md).

## Scope (smallest that works)
1. yoke: a reader for dhnt.facets/v1 (ordered list, first match; name, when, can, status, fallback; when = owner | member | member:GROUP | circle:NAME | account | *), evaluated by the owner's console per request after the relationship stamp; the app facet stamped as one more console-to-app header, never accepted inbound; JSON reports it.
2. Rights are enforced on the owner's app only; a member's copy (data mode upstream) cannot widen its facet. Test: a copy declaring a wider facet still gets the owner's rights.
3. shape-lint: refuse member:GROUP naming a group the owner does not have, an active facet with no can, and a facet that falls back to itself.
4. conform: one pass per active facet against the app's JSON.
5. club: drop its own matcher in favour of the stamped facet, keeping facets.go as the reference test of the grammar; embedded mirror regenerated.

Out of scope: how a caller gets into a group (owner adds the member, or R10 item 5 access by alias), payment, expiry.

## Acceptance
Gate host, fakes: club with facets gold (member:gold), member, public (*): a gold member, a plain member, an outsider and an anonymous caller each get their facet's rights and view through the console, as JSON over the CLI; a dormant gold falls back to member; shape-lint refuses the three bad cases with cause and fix; a member's upstream copy cannot raise its facet. The six-starter table stays green.
