---
id: dd6f0eb54527
kind: bug
title: bashy gh refuses gh's own --json flag
seq: 3785
status: todo
priority: p0
labels:
    - applet
created: 2026-12-06T21:14:52.134371Z
---

Found in Sprint 795. 'bashy gh repo view OWNER/REPO --json name' fails with 'bashy: --json unsupported for gh' and a hint to use bashy adapt. --json FIELDS is a documented gh flag (gh repo view, pr list, issue list and others). The front door intercepts --json before gh sees it. Owner rule: a legitimate flag refused is p0; fix with a test per documented use.
