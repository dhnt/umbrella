---
id: f53eeb4c610f
kind: feature
title: A3 Let Niwota visitors personalize their reading settings
seq: 3605
status: done
priority: p1
labels:
    - accessibility
    - niwota
created: 2026-12-04T21:01:58.619647Z
assignee: codex-gpt5.6-sol
sprint: 792
sprint_id: 88d28449-dce7-53c9-b45d-b7a533dc4eaf
sprint_title: Niwota public landing page accessibility pilot
closed: 2026-12-04T22:29:52.348567Z
closed_by: codex-gpt6.2-sol
---

Depends on the A2 shared tokens and base layout. Pilot a small first-party display settings control on the public root. Include Follow system and Reset and offer larger text and reduced motion as the initial independent controls. Only ship additional controls if the audit demonstrates a need. Use browser-local persistence and apply changes immediately. Respect forced colors and preserve reduced motion requested by the operating system. Avoid collecting or syncing these settings to an account during the pilot.

Acceptance
- Verify clear accessible names and states with browser role and state assertions. Exercise every control and reset by keyboard in Playwright. Changes and reset take effect immediately. Preferences survive reload in the same browser when storage is available. The default page and sign-in link work when storage or JavaScript is unavailable.
- Verify combinations with browser zoom, text spacing, OS theme changes and forced colors. Confirm the setting changes affect only the visitor's presentation and introduce no clipping, hidden controls, contrast failure or state changes to profile publication.
- Record browser-runner commands, candidate revision and results. Track optional participant feedback on default and personalized states as follow-up. Automated evidence covers the observable behavior and semantics of this pilot.
