---
id: 096a26fbbbdc
kind: feature
title: install-agent target for a headless stand-in harness
seq: 3679
status: todo
priority: p2
labels:
    - test
created: 2026-12-05T11:30:00.899502Z
---

Sprint 794 R3 finding (2026-12-05): the agent-bench benchbot stand-in reads stdin interactively, while a seat director starts harnesses headless; install-agent has no stand-in target. The starter gate's dispatch case already starts a headless stand-in (tests/starter-gate-e2e/harness); wanted: that stand-in installable through install-agent so recipes can wire it like a real harness.
