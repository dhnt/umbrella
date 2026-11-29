---
id: 98624a425be7
kind: spike
title: 'V3: pinned sources for a one-file app (gomod fence, module cache facts)'
seq: 883
status: done
priority: p2
labels:
    - shapeware
created: 2026-11-29T10:12:15.352658Z
assignee: claude-fable5.2
sprint: 754
sprint_id: 3eb18571-f8ea-5e1d-9113-328c469005cf
sprint_title: 'One shaping workflow: one-file apps and module-pinned sources (validation)'
closed: 2026-11-29T10:19:15.472024Z
closed_by: claude-fable5.2
---

Problem: rulings say pinned sources only and go.mod only when there is a dependency; the facts that decide the spec wording are unmeasured. Behaviour: a one-file app with a gomod fence resolves a pinned module. Verification: recorded as measured, with commands and output: file modes of files in the module cache, and what go mod tidy does to a require that nothing imports. Code inspected 2026-11-29: bashy/examples/manifests/gomod/build.bsh (existing gomod fence), yoke/pkg/gomod (runs the go command). Plan: docs/sprint-754-master-execution-plan.md.
