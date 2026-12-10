---
id: be9b532f76da
kind: bug
title: F3 Root-cause collaboration-e2e browser runner failures (brainstorm, whiteboard)
seq: 124
status: done
priority: p2
labels:
    - collaboration-followup
created: 2026-11-11T09:56:31.263532Z
assignee: claude-opus5.5-s832
sprint: 832
sprint_id: 4225137f-3c67-57cd-a679-1699688b4076
sprint_title: Fix all known bugs and cut bashy/outpost rc.50 + cloudbox train (no features)
closed: 2026-12-10T19:00:54.362594Z
closed_by: claude-opus5.5-s832
---

Pre-existing (bashy todo b29cbe96b2d3): on the Linux test host with node 22, Playwright 1.65, Chromium 1254 both runners fail identically at bashy 10d55bf3 and b7d70e4c (brainstorm: #createSession never actionable; whiteboard: flaky between browser-test.mjs:53 and :66). Root cause before fix: find the last green venue/versions (docs/plan-collaboration-e2e.md), reproduce, bisect venue vs code, record cause, fix where it lives. Add node >= 20 to the gate preflight.

## Root cause found (2026-12-10, rc.49 S7, claude-opus5.5-s813)

tests/collaboration-e2e/run.py requires examples/whiteboard/browser-test.mjs ("whiteboard browser runner absent", exit 2 before any assertion). Bashy commit 93a5de97 (feat(examples): add shapeable whiteboard fork wrapper) deleted that file and did not update the suite, so the suite is BLOCKED on every candidate since then, including rc.49 (92fb232f). Classification: test defect. Fix: point the suite at the whiteboard's current browser check (or restore a runner) in the same change; do not skip the suite.
