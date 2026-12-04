---
id: 7977489fdf91
kind: feature
title: A2 Make the Niwota landing page meet WCAG 2.2 AA by default
seq: 3604
status: done
priority: p1
labels:
    - accessibility
    - niwota
created: 2026-12-04T21:01:58.129828Z
assignee: claude-sonnet5.5
sprint: 792
sprint_id: 88d28449-dce7-53c9-b45d-b7a533dc4eaf
sprint_title: Niwota public landing page accessibility pilot
closed: 2026-12-04T22:14:02.129366Z
closed_by: codex-gpt6.2-sol
---

Depends on A1. Fix verified barriers at the source using the existing Niwota shared public chrome and design tokens. Keep the full informational page and Sign in link usable without JavaScript. Use native semantic elements, readable contrast, visible and unobscured focus, predictable keyboard navigation, and descriptive accessible names. Respect light/dark preferences, reduced motion, contrast preferences and forced colors. Preserve anonymous root GET/HEAD behavior, the existing sign-in destination, public card visibility and indistinguishable unknown/hidden 404s.

Acceptance
- Address every applicable A/AA failure found in A1 on the scoped root. Record agent-runnable tagged results by criterion and exact candidate revision. List applicable criteria that available evidence leaves unverified.
- Verify 200% text resizing, 320 CSS px reflow as applicable, WCAG text-spacing overrides, supported light/dark and forced-colors states, and reachability and activation of Sign in via keyboard. Exercise shared chrome on a public profile and the common 404 for regressions. Preserve the existing no-JavaScript path.
