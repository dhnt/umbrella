---
id: 47d4ea4cdb54
kind: spike
title: A1 Audit the Niwota public landing page and record the accessibility baseline
seq: 3603
status: done
priority: p1
labels:
    - accessibility
    - niwota
created: 2026-12-04T21:01:57.632164Z
assignee: codex-gpt5.6-sol
sprint: 792
sprint_id: 88d28449-dce7-53c9-b45d-b7a533dc4eaf
sprint_title: Niwota public landing page accessibility pilot
closed: 2026-12-04T22:09:45.590917Z
closed_by: codex-gpt6.2-sol
---

Pilot scope is the anonymous public landing page at https://niwota.info/, where visitors learn about the account-owner network and find the sign-in entry to create a card. Use Sprint 782 root story 40fd62339405 and docs/design-niwota-profile-page.md as the existing contract. Profile cards and 404 pages are shared-chrome regression fixtures. Authenticated account screens and social features are outside the pilot.

## Research as of 2026-12-04

- Engineering target is WCAG 2.2 AA, using semantic HTML, usable keyboard focus, accessible names and contrast. WCAG 3.0 remains a Working Draft. Confirm any applicable legal or procurement requirements independently of the engineering target.
- Use WCAG-EM 2.0 to scope the evaluation and report evidence. Use Playwright for keyboard navigation and accessibility semantics, and axe for detectable failures. Record manual assistive-technology testing and feedback from people with disabilities as follow-up.
- Honor OS and browser preferences using CSS and support browser zoom and text-spacing overrides. WAI-Adapt and the experimental User Preferences API are future options. First-party display controls are personalization; require the default page to meet the accessibility target.
- ATAG 2.0 is relevant when owners author and publish shared pages. Sprint 782 already has owner-controlled shaping. Record how its existing verify and preview can carry accessibility evidence if the pilot is later extended to owner cards.

Public sources
- https://www.w3.org/TR/WCAG22/
- https://www.w3.org/TR/wcag-3.0/
- https://www.w3.org/TR/wcag-em-2/
- https://www.w3.org/WAI/test-evaluate/involving-users/
- https://www.w3.org/TR/ATAG20/
- https://www.w3.org/WAI/adapt/
- https://developer.mozilla.org/en-US/docs/Web/API/User_Preferences_API
- https://www.ada.gov/resources/2024-03-08-web-rule/
- https://digital-strategy.ec.europa.eu/en/policies/web-accessibility-directive-standards-and-harmonisation
- https://eur-lex.europa.eu/eli/dir/2019/882/oj

Acceptance
- Identify the hosted dev revision, confirm the anonymous root contract and the public journey through activation of the Sign in link, and record route and viewport coverage, third-party dependencies if present, browser and tool versions, and findings mapped to WCAG criteria with reproduction and severity. Identify applicable criteria the available evidence leaves unverified.
- Check existing Sprint 782 evidence before repeating work. A read-only live check on 2026-12-04 returned HTTP 404 at the root. Audit the served dev candidate on the gate host and record public smoke testing as a release-train item. Scope conclusions to the evaluated page and entry link.
