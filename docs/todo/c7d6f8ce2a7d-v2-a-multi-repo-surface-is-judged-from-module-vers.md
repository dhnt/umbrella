---
id: c7d6f8ce2a7d
kind: spike
title: 'V2: a multi-repo surface is judged from module@version'
seq: 882
status: done
priority: p1
labels:
    - shapeware
created: 2026-11-29T10:12:15.077723Z
assignee: claude-fable5.2
sprint: 754
sprint_id: 3eb18571-f8ea-5e1d-9113-328c469005cf
sprint_title: 'One shaping workflow: one-file apps and module-pinned sources (validation)'
closed: 2026-11-29T10:19:14.199356Z
closed_by: claude-fable5.2
---

Problem: a spec names one repo URL and one commit; the operator ruled go.mod the one dependency manifest, so module@version must be able to stand for it. Behaviour: one surface whose implementation spans two repos is resolved with the Go module tooling (no git clone, no sibling checkout), built with GOWORK=off and judged from a folder standing alone. Verification: its contract passes via conform run on a gate host; record what go install pkg@version does for a module with replace lines and whether a build inside the read-only module cache works. Gate host only, under a claim. Code inspected 2026-11-29: bashy/shapeware/*/SKILL.md and dag.md, outpost/shapeware/member-access, bashy and outpost go.mod. Plan: docs/sprint-754-master-execution-plan.md.
