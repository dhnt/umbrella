---
id: b79bd0e443bb
kind: bug
title: 'release-signing-status.py read-note decodes the notes with the platform codec: Windows signature-qa fails on UTF-8 notes'
seq: 3963
status: done
priority: p1
labels:
    - release
created: 2026-12-10T11:27:39.431679Z
assignee: claude-opus5.5-s832
sprint: 832
sprint_id: 4225137f-3c67-57cd-a679-1699688b4076
sprint_title: Fix all known bugs and cut bashy/outpost rc.50 + cloudbox train (no features)
closed: 2026-12-10T19:01:00.784942Z
closed_by: claude-opus5.5-s832
---

rc.48 (run 48153974255) and rc.49 (run 48534218294) both failed signature-qa (windows) with UnicodeDecodeError cp1252 at scripts/release-signing-status.py:9, pathlib.Path(...).read_text() without encoding. Root cause: product (script) defect; the Windows runner's default codec is cp1252 and release notes carry em-dashes and curly quotes. Workaround both times: ASCII-normalize the notes, gh release edit, dispatch again. Fix: read_text(encoding='utf-8') plus a test with non-ASCII notes; and bashy-release draft should run read-note under a cp1252 default so the draft preflight catches it before dispatch.
