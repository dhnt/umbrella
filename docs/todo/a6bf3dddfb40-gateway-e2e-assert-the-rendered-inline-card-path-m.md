---
id: a6bf3dddfb40
kind: task
title: 'Gateway e2e: assert the RENDERED inline card path (MCP Apps ui:// resource shown by a fake MCP Apps host), not only the open-link fallback; Sprint 767 V12 observed only open-link for every client'
seq: 3474
status: todo
priority: p2
created: 2026-12-02T22:08:57.222492Z
---

Release freeze venue rule (Sprint 779 conductor, 2026-12-03, binding): do not claim or use the gate host, the Windows host or any other test host or shared machine; run only the targeted unit tests for the directory you changed, on this machine; Windows and Linux runs are owed after the freeze-end announcement and are not yours to run. No merges to any default branch, no pin bumps, no tags, no deploys.

## Triage, 2026-12-04

Sprint 787 G6 and Sprint 786 M6 do not assert card rendering; this item remains the one place for it.
