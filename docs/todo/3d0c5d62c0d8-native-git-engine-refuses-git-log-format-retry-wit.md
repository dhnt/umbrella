---
id: 3d0c5d62c0d8
kind: bug
title: native git engine refuses 'git log --format=...' (retry with --external)
seq: 4011
status: done
priority: p0
labels:
    - git
    - applet
created: 2026-12-10T18:15:08.178798Z
assignee: claude-opus5.5-s832
sprint: 832
sprint_id: 4225137f-3c67-57cd-a679-1699688b4076
sprint_title: Fix all known bugs and cut bashy/outpost rc.50 + cloudbox train (no features)
closed: 2026-12-10T20:09:18.47266Z
closed_by: claude-opus5.5-s832
---

Seen 2026-12-10 on the dev box while triaging Sprint 832: 'git log -3 --format=%B----' in the umbrella printed 'git log -3 --format=%B---- is not served by the native git engine; retry with --external=true to run it on a host git: git: not supported by the pure-Go implementation'. --format/--pretty=format: is a documented git log option and agents use it constantly. Owner rule (agents are the customer): a legitimate flag refused is p0. Expected: native git log serves --format/--pretty with the common placeholders (%H %h %s %B %an %ae %ad %ci %d), or transparently falls back to the host git. Test per placeholder against real git output. Also seen in the same session: 'ps ax' refused (unexpected operand) — same class as 6b2ab3f7 (ps aux); fix them together there.
