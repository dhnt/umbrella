---
id: 7fa59ad9d42c
kind: doc
title: 'M7: Track the Meta AI consumer door and decide the MSP direction'
seq: 3561
status: wontfix
priority: p3
reporter: muse
created: 2026-12-04T14:19:53.344796Z
sprint: 786
sprint_id: ee0d607f-8a2b-5a7c-bbcf-4c86021eb0da
sprint_title: 'Meta Muse pilot: bashy gateway behind Muse'
closed: 2026-12-06T08:33:47.201737Z
---

Backlog; depends on M1; can run alongside M2-M6. FINDINGS: (1) Consumer track - Meta AI's Muse assistant admits no custom connector by URL on any plan (live 2026-12-01, kb connect-vendor-agent-uis); third parties go through the Meta AI Connectors early-access program at dev.meta.ai/products/connectors, applied 2026-12-01, current status unknown; its desktop app is macOS-only with no documented MCP support, so desktop/mobile/browser for the consumer assistant cannot be piloted until Meta accepts. Sprint 785 R7 built vendor-recheck (examples/vendor-recheck skill-script) but no story owns re-checking Meta on a cadence. (2) MSP track - 'muse serve' hosts muse sessions over stdio (MSP wire, 'muse schema' exports JSON Schema/TypeScript); bashy already runs muse workers by spawning the CLI (weave/meet force-inject SHELL+shim; agents muse-wonder etc. in 'bashy agent list'). Whether bashy should also act as an MSP client to host muse, instead of only shelling the binary, is an undecided architectural fork that affects session durability, approval ownership (MSP selects approval on the wire; sandbox posture is fixed at host construction) and any future bashy-fronted muse UI. SCOPE: re-check the early-access status with the owner and set the next vendor-recheck date in the consumer entry; write the MSP decision as a kb page through bashy kb verbs (recommendation to test: keep CLI-spawn as the only supported path now; revisit MSP only if a bashy-hosted muse UI is wanted), with the approval/sandbox consequences stated. ACCEPTANCE: consumer catalog entry carries a current dated status and next re-check; kb page passes kb lint and states the MSP decision with rationale; no code. Close the sprint's filing loop with 'bashy kb retro'.

## Triage, 2026-12-04

Reduced to tracking only, priority p3: the dated status of the early-access application and the next re-check date, as catalog data, done together with M1. The question of bashy hosting Muse over its session protocol is moved out (todo 2e09ba5b): it is the opposite direction from this sprint's goal.

## Closed, 2026-12-06

Closed wontfix, 2026-12-06: not required to set Muse up as a person's primary interface to bashy (owner review of Sprint 786; plan section 'M2 result and rescope, 2026-12-06'). No work was done. The dated re-check of the Meta AI consumer door is part of M1 (54571d421c1b), which splits that entry; the session-protocol question already lives on todo 2e09ba5b5143.
