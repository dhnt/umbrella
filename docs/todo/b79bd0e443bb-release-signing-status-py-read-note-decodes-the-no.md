---
id: b79bd0e443bb
kind: bug
title: 'release-signing-status.py read-note decodes the notes with the platform codec: Windows signature-qa fails on UTF-8 notes'
seq: 3963
status: todo
priority: p1
labels:
    - release
created: 2026-12-10T11:27:39.431679Z
sprint: 827
sprint_id: 60d118aa-c2fd-5db8-bf1b-7fd87cfe1cef
sprint_title: 'rc.50: chat read fix and the beta validation (813 S7 follow-up)'
---

rc.48 (run 48153974255) and rc.49 (run 48534218294) both failed signature-qa (windows) with UnicodeDecodeError cp1252 at scripts/release-signing-status.py:9, pathlib.Path(...).read_text() without encoding. Root cause: product (script) defect; the Windows runner's default codec is cp1252 and release notes carry em-dashes and curly quotes. Workaround both times: ASCII-normalize the notes, gh release edit, dispatch again. Fix: read_text(encoding='utf-8') plus a test with non-ASCII notes; and bashy-release draft should run read-note under a cp1252 default so the draft preflight catches it before dispatch.
