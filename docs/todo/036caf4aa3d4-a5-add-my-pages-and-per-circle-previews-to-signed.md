---
id: 036caf4aa3d4
kind: feature
title: A5 Add My pages and per-circle previews to signed-in Niwota navigation
seq: 3608
status: done
priority: p1
labels:
    - niwota
    - hosted
    - accessibility
created: 2026-12-04T21:17:30.331036Z
assignee: codex-gpt6.2-astra
sprint: 792
sprint_id: 88d28449-dce7-53c9-b45d-b7a533dc4eaf
sprint_title: Niwota public landing page accessibility pilot
closed: 2026-12-04T21:50:11.949922Z
closed_by: codex-gpt6.2-sol
---

The account owner needs a visible route from the public Niwota landing page to their own profile and each configured circle's page after sign-in. The live root returned HTTP 404 on 2026-12-04. Build on Sprint 782 T3 (60e1fbfb9acf), the hosted root landing page and existing sign-in, card selection, and shaping workflow.

## Behavior

- Return to Niwota through the existing trusted sign-in flow and offer a visible My pages link on the signed-in landing page. The owner view lists the account's main card and every configured circle card, with descriptive links and a clear empty state that points to the existing setup instructions. Support accounts with zero cards and accounts with only circle cards.
- Give the owner a direct link to their public-facing URL when a public card is available, and an authenticated preview for each configured circle. Each preview shows the effective page for that circle using the same default-versus-approved-variant logic as real delivery. Make the audience and visibility clear in the owner view. Visiting the normal profile URL while signed in as the owner continues to follow the ordinary owner selection rules.
- Reuse authenticated owner preview and current server-side audience selection. Visiting or previewing a card never changes visibility, membership or publication state. Keep the existing viewer URL and privacy behavior. A circle preview link requires owner authorization, including when copied or refreshed.

## Acceptance

- Use fixture accounts and browser keyboard and accessible-role assertions to verify that a signed-in owner reaches My pages from the landing page and can open the main card and each configured circle preview. Test zero cards, only a circle card, a public card with two circles, and at least one approved variant. Verify the current default fallback if an approved variant is unavailable.
- Anonymous visitors, signed-in nonowners and members without owner access cannot list another owner's circle pages or open owner previews. Direct requests and cache behavior must preserve existing visibility and unknown/hidden 404 parity. The public root remains accessible to anonymous visitors.
- Record automated commands, results and exact revision from the hosted dev candidate on the gate host. Include the landing-to-My-pages journey in the hosted train smoke check.
