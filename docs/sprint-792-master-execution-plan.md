# Sprint 792 · Niwota landing page and owner navigation

Deliver an accessible public Niwota landing page with personal reading preferences, and give the signed-in owner a clear route to their card and each configured circle preview. The Bashy sprint card and its five stories define acceptance.

## Execution order

1. **A1 `47d4ea4cdb54`** captures a repeatable baseline on the current hosted dev candidate on the gate host. Inspect the signed-out root, sign-in entry, and existing root and profile regression evidence from Sprint 782 T3 `60e1fbfb9acf`. Record route status, browser and test-tool versions, applicable WCAG criteria, and reproducible findings. Record any criteria the available evidence leaves unverified. The live root returned HTTP 404 on December 4, 2026. Use hosted dev for the sprint gate.
2. **A2 `7977489fdf91`** remediates verified defects in the default public page and shared chrome after the baseline. Freeze the existing route and visibility behavior. Use semantic HTML and the existing public templates and tokens. Verify sizing, reflow, text-spacing overrides, keyboard focus, color and reduced motion.
3. **A3 `f53eeb4c610f`** adds browser-local reading preferences on top of the accessible default. Use Playwright to verify names and states, keyboard operation, settings persistence and reset, OS and browser preference combinations, and the default path with JavaScript and storage unavailable.
4. **A5 `036caf4aa3d4`** implements My pages after sign-in and authenticated previews for the owner's configured circles. Inspect identity, return navigation, effective card selection and cache behavior while A1 runs. Coordinate changes to shared rendering and route files with A2 and A3 before integrating. Use fixture accounts to verify the keyboard journey, zero-card, circle-only and multi-circle accounts, an approved variant and its default fallback, and denial for nonowners.
5. **A4 `f54b13175c32`** prepares a browser regression matrix after A1, then verifies the integrated frozen candidate. Run the existing hosted profile route and visibility checks and Playwright/axe checks of accessible semantics, keyboard journeys, resize/reflow, text spacing, reading settings and owner previews. Record revision, environment, commands and results. Reuse trusted evidence from the same revision and test inputs.

## Integration and evidence

- Use isolated workspaces off current remote heads and preserve unrelated work in shared checkouts. Verify dependency drift and reconcile any touched pins before submission.
- Use the established gate host and browser venue. Record the shared claim and runner in sprint continuity. Keep restricted hosted evidence in the hosted workspace and record only public summaries here.
- Keep the public landing page available without JavaScript. Preserve existing viewer visibility, shared-chrome rendering, and identical responses for unknown and hidden profiles. The owner preview is read-only and requires the existing owner authorization.
- Review and accept each story as soon as its commit-pinned evidence passes. Run the integrated gate once against the frozen hosted dev revision and close when it passes. The 48-hour cutoff is the delivery ceiling.
- Keep WCAG 2.2 AA as the engineering target. Specify which applicable criteria the available evidence leaves unverified. Record manual screen-reader testing and feedback from people with disabilities as follow-up. Browser semantics and axe can verify observable names, roles and states, while actual announcements, ease of use and subjective recovery from confusion need direct observation. Release and live verification follow the coordinated train.
