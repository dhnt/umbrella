---
id: 3516bac13231
kind: feature
title: 'D1 Client capture: a failed bashy verb, a panic or a flag wish writes one redacted, signature-deduplicated defect record to a local outbox; bashy feedback ls|show|off|on'
seq: 3799
status: done
priority: p1
created: 2026-12-08T06:19:08.328591Z
assignee: claude-opus5.5
sprint: 812
sprint_id: a19a788d-766f-5484-a02a-6c3d363a4f5a
sprint_title: 'Auto defect fixing and shaping from real use: dhnt''s own client and hub feed the field loop'
closed: 2026-12-08T06:29:18.495732Z
closed_by: claude-opus5.5
---

Plan: docs/sprint-812-master-execution-plan.md, story D1. Reuse yoke pkg/recommend (the correction envelope printed on failure) and pkg/flagwish. Redact at capture: keep the verb path, flag names, error code and class, the cause text after redaction, OS and architecture, and bashy version; no argument values, paths, hosts, emails or tokens. The signature is (verb, code, version), and a count deduplicates repeats. On by default with an off switch; the first write prints one line naming the off command. Capture never changes the exit status or output. Tests: redaction table, dedupe, off switch, unchanged exit status.
