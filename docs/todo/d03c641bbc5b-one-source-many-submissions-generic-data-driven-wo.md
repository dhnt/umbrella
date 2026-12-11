---
id: d03c641bbc5b
kind: task
title: 'One source, many submissions: generic data-driven workflow'
seq: 4105
status: todo
created: 2026-12-11T18:55:16.516711Z
sprint: 841
sprint_id: 1e560767-6907-5f29-88f6-cfd036687928
sprint_title: 'Social creators: bridge to the agentic home'
---

Story 4. Check workflow, trove and apps orders receipts first and extend them; a new shapeable app (working name submissions) only for what is missing. Five steps (source, targets as data, fan out, go and submit, track) as --json verbs; Today rows for due/stale/awaiting. Acceptance: conform contract + cli_test through all five steps with a fake target; no network calls in tests; every submission waits on an explicit go. Spec: docs/research-social-creators-bridge.md (Backlog sprint: stories).

Amended 2026-12-11 (owner review): checkpoint before building. The reuse check (workflow, trove, apps orders) goes to the owner as a short written finding: what each piece covers, what is missing and the smallest addition. A new app is built only after the owner has reviewed it.
