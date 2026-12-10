---
id: f1b961c57139
kind: feature
title: 'Failure reports: closed fields and a fix-class table (who can fix what)'
seq: 4019
status: todo
priority: p2
labels:
    - feedback
created: 2026-12-10T19:49:05.219711Z
---

Source: study of github.com/agentvivekkumar/dontbemichael, 2026-12-10 (docs/designs/auto-report-failures.md, src/shared/failureReport.ts, tools/failure-reports/ in that repository).

What it does there: a failure report holds only values from fixed lists (kind, detail, error name in letters only, up to 8 stack frames from the program's own files, a 12-hex fingerprint over kind, detail, name and frames). No message text is sent, so nothing private leaves and nothing in a report can steer a maintainer's agent. A table in code, never a model, splits failures developers can fix from failures the person can fix (sign-in, credit, disk full, missing tool); the second kind becomes a question to the person and is never reported. A test fails when an error kind has no class. Each release files a canary report and the release run fails if it has not arrived.

Why here: docs/design-autonomous-feedback-loop.md says every stage exists and the loop breaks at the joins; live users are meant to report automatically.

First step: verify the gap before any build. Inspect yoke pkg/feedback/feedback.go (Capture) and pkg/issue/intake.go: what leaves the machine today, whether redaction can be replaced by closed fields, and whether a fix class already exists.

Smallest change: the fix-class table with its coverage test; closed fields in the outgoing record. A release canary is a release-train item, not part of this story. Whether reporting is on by default is the owner's decision.
