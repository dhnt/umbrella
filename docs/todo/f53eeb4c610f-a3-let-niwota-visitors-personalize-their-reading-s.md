---
id: f53eeb4c610f
kind: feature
title: A3 Let Niwota visitors personalize their reading settings
seq: 3605
status: todo
priority: p1
labels:
    - accessibility
    - niwota
created: 2026-12-04T21:01:58.619647Z
sprint: 792
sprint_id: 88d28449-dce7-53c9-b45d-b7a533dc4eaf
sprint_title: Niwota public landing page accessibility pilot
---

Depends on the A2 shared tokens and base layout. Pilot a small first-party display settings control on the public root. Include Follow system and Reset and offer larger text and reduced motion as the initial independent controls. Only ship additional controls if the audit demonstrates a need. Use browser-local persistence and apply changes immediately. Respect forced colors and preserve reduced motion requested by the operating system. Avoid collecting or syncing these settings to an account during the pilot.

Acceptance
- Controls have clear names and states and work by keyboard and screen reader. Changes and reset take effect immediately. Preferences survive reload in the same browser when storage is available. The default page and sign-in link work when storage or JavaScript is unavailable.
- Verify combinations with browser zoom, text spacing, OS theme changes and forced colors. Confirm the setting changes affect only the visitor's presentation and introduce no clipping, hidden controls, contrast failure or state changes to profile publication.
- Collect usability feedback from people with disabilities using the default and personalized states, document the resulting decisions, and verify any fixes within the pilot scope.
