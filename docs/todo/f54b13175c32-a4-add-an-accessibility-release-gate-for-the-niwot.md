---
id: f54b13175c32
kind: test
title: A4 Add an accessibility release gate for the Niwota public landing page
seq: 3606
status: done
priority: p1
labels:
    - accessibility
    - niwota
created: 2026-12-04T21:01:59.115413Z
assignee: codex-gpt6.2-astra
sprint: 792
sprint_id: 88d28449-dce7-53c9-b45d-b7a533dc4eaf
sprint_title: Niwota public landing page accessibility pilot
closed: 2026-12-04T22:30:09.53618Z
closed_by: codex-gpt6.2-sol
---

Depends on A1 for the test matrix, and on A2 and A3 for final evidence. Reuse the hosted browser test venue and build on the Sprint 782 axe intent and existing route/privacy tests. Use Playwright and axe-core for agent-runnable evidence on the exact candidate. Capture media emulation, browser semantics and keyboard journeys, and document applicable WCAG criteria the available evidence leaves unverified. For a later owner-card shaping pilot, document where rendered accessibility evidence would attach to the existing verify/preview and owner approval for a candidate revision. This sprint exercises the public root and its settings.

Acceptance
- Run browser checks on the served root with default and supported preference combinations, including the Sign in entry. Smoke-test shared chrome on a public profile and the common 404. Keep the existing hidden/unknown parity and GET/HEAD checks. Record commands, revisions, scope and results.
- Verify focus order and visibility, accessible names, roles and structure, and the public sign-in journey using browser automation. With fixture accounts, verify keyboard navigation to My pages, effective preview and fallback for configured circles, and denial for nonowners. Link A1–A3 and A5 evidence tied to the same candidate and inputs. Record manual screen-reader behavior and real-participant feedback as follow-up, together with applicable criteria and usability questions left unverified.
- Run acceptance on the frozen hosted dev candidate on the gate host. Record a train smoke test for the live root and sign-in entry after the coordinated release. Follow the hosted release policy.

References
- https://playwright.dev/docs/accessibility-testing
- https://www.w3.org/TR/wcag-em-2/
