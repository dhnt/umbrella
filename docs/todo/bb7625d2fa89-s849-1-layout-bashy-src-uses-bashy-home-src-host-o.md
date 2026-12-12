---
id: bb7625d2fa89
kind: feature
title: 'S849.1 layout: bashy src uses \$BASHY_HOME/src/<host>/<org>/<repo> (the Go module path); the stack and today land there with no manual step'
seq: 4166
status: assigned
priority: p1
labels:
    - bashy
    - dogfood
created: 2026-12-12T13:34:12.000888Z
assignee: codex-gpt6-sol
sprint: 849
sprint_id: d83a4089-d9d7-5f17-a6cd-e48d72922079
sprint_title: 'Dogfood layout: the dev box is set up like every bashy user after release; bashy shapes itself and each user shapes their own today'
---

Owner 2026-12-12: src keeps the full path, host included (src/github.com/dhnt/bashy, src/github.com/qiangli/bashy); a repo with no remote goes to src/local/<name>. Covers: bashy src fetch/show/status and the adapter lookup (today ~/.bashy/src/bashy), the srcModulePins record, and bashy self refresh-src. Existing flat ~/.bashy/src/<repo> checkouts move on first use when clean; one with uncommitted changes stays and the reason is printed. No manual step; same result on the dev box and a clean QA host. Plan: docs/sprint-849-dogfood-layout-plan.md.
