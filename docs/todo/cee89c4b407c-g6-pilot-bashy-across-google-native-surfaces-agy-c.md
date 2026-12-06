---
id: cee89c4b407c
kind: test
title: 'G6: Pilot bashy across Google native surfaces (agy CLI, Antigravity App, Web, Gemini Web/Mobile and Spark)'
seq: 3567
status: wontfix
priority: p2
reporter: agy
created: 2026-12-04T14:45:20.491118Z
sprint: 787
sprint_id: dd73f5d9-4779-5a23-b8e7-0b8f100871d0
sprint_title: 'Google native pilot: bashy gateway behind Antigravity and Gemini'
closed: 2026-12-06T08:38:17.152472Z
---

Backlog; depends on G2 and G4 (remote OAuth legs gated on the next hosted release train carrying G2's allowlist). Sister to Sprint 783 O3, Sprint 785 R6 and Sprint 786 M6. SCOPE: following [[kb:add-an-agentic-tool-to-bashy]] step 7 with a paired online host and owner consent clicks only, run the live pilot across Google's native non-IDE surfaces: (1) agy CLI on macOS, Linux and Windows (local stdio door + remote door), (2) Antigravity App desktop in both Knowledge Work and Software Engineering layouts (verifying live io.modelcontextprotocol/ui card rendering for L3 evidence, plus mobile browser Remote Control PWA), (3) Antigravity Web at antigravity.google.com (Remote Agents), (4) Gemini Web at gemini.google.com, (5) Gemini Mobile on Android and iOS (auto-synced Connected App), (6) Gemini Desktop on macOS/Windows (confirming G2's MCP visibility result), and (7) Gemini Spark background task/schedule. On each reachable surface: pass read-only hosts check (L1), trigger one consequential action settled via declared elicitation capability or digest-bound approve fallback, and discover/add/use one third-party app through bashy alone. Record dated live YYYY-MM-DD evidence per surface in connect_recipes.yaml (level + level_note) and save baseline vendor-recheck JSON. ACCEPTANCE: connect_recipes.yaml schema test passes with dated live results on every targeted Google surface; unverified/blocked surfaces carry concrete dated blockers with zero hand-edited workarounds.

## Triage, 2026-12-04

Rescoped to close on automated evidence, as Sprint 785's R6 did. Acceptance: (1) the real-executable install sequence with agy in a throwaway home on Windows, macOS and Linux; (2) the Google profiles passing the shared suite (G4); (3) the fake-gateway OAuth test (G2) and the hosted allowlist verified on the gate host (G2h); (4) one third-party app through bashy alone, by the suite's fixture app. Not claimed: what each of the eight live surfaces shows on the owner's account (cards, mobile, Spark). Those rows stay unverified with their date; a live look is optional after go-live and after the release train.

## Closed, 2026-12-06

Closed wontfix, 2026-12-06: not required to set Google's tools up as a person's primary interface to bashy (owner review of Sprint 787, same cut as Sprint 786; plan section 'Door check and rescope, 2026-12-06'). No work was done. Setup is proven by the real-executable checks on G2 (9a47658f9127) and G3 (85bfbf8fd13d); the live sign-in to Gemini on the web is a release-train item under G2h (bd8d4071f62d).
