---
id: 52677f24a267
kind: bug
title: 'sprint board: giant chat icon in the Needs-you alert'
seq: 3609
status: assigned
priority: p1
labels:
    - board
created: 2026-12-04T21:26:17.211645Z
assignee: claude-opus5.5
---

Symptom: on the sprint board (/sprint/), the Needs-you alert shows a chat
icon as large as the row.

Root cause (product defect, yoke webconsole): yoke 6b6bb020 (2026-12-03)
added the 1:1 chat link beside the asker in Needs-you rows. The link's svg
carries only a viewBox, and its sizing rules in artifact/app.css were scoped
to `.bd-sprint .conversation-link`, so outside a sprint card the svg filled
its container. The board's "create a new sprint" chat link had the same gap.
Not related to the bashy/ycode dependency change.

Fix: the .conversation-link rules are unscoped (sized wherever the link
lands). TestDOMSprintNeedsYouReadOnly now raises a need with an asker and
asserts the icon renders at most 24px square.

Evidence: go vet -tags verifydom passes. The DOM test was NOT run: Chrome
tests are barred on the dev box and yoke CI has not run since 2026-11-09;
run it in the next gate-host verifydom pass (Chromium image). Reaches the
dev box with the next bashy build the owner installs.

Landed 2026-12-04: yoke 04318a80, ycode 7d60a6d, outpost e2d0c63, bashy 806d3ba5.
