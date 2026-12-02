---
id: 56f86d8e8fe3
kind: test
title: Prove both Tessaro marketplace provider configurations
seq: 3456
status: todo
priority: p0
created: 2026-12-02T17:28:33.192204Z
sprint: 772
sprint_id: 236075b7-a000-5527-83f5-aea5f943fde6
sprint_title: Tessaro marketplace readiness for OpenAI and Anthropic
---

Demonstrate request, generation, verification, diff, isolated preview, owner approval, and rollback on a sample app. Use OpenAI defaults for every model-backed role in the OpenAI demo and Claude defaults in the Anthropic demo. Run an administrator-approved reviewer override and verify the same controls. Record the provider used by each role. Spec: docs/plan-tessaro-marketplace-listings.md.

Conductor triage (2026-12-02): depends on Sprint 773 W1/W2 (6449b0585e3c): the per-role provider defaults (OpenAI defaults, Claude defaults, the approved reviewer override) are agents provisioned into chain links; build the demo on that mechanism, not a separate one.
