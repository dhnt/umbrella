---
id: dd6f0eb54527
kind: bug
title: bashy gh refuses gh's own --json flag
seq: 3785
status: done
priority: p0
labels:
    - applet
created: 2026-12-06T21:14:52.134371Z
assignee: claude-opus5.5-s832
sprint: 832
sprint_id: 4225137f-3c67-57cd-a679-1699688b4076
sprint_title: Fix all known bugs and cut bashy/outpost rc.50 + cloudbox train (no features)
closed: 2026-12-10T19:01:07.626988Z
closed_by: claude-opus5.5-s832
---

Found in Sprint 795. 'bashy gh repo view OWNER/REPO --json name' fails with 'bashy: --json unsupported for gh' and a hint to use bashy adapt. --json FIELDS is a documented gh flag (gh repo view, pr list, issue list and others). The front door intercepts --json before gh sees it. Owner rule: a legitimate flag refused is p0; fix with a test per documented use.
