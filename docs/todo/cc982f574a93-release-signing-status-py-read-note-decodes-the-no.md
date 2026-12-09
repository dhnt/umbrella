---
id: cc982f574a93
kind: bug
title: release-signing-status.py read-note decodes the notes with the platform default encoding (cp1252 on Windows runners)
seq: 3856
status: todo
priority: p1
labels:
    - release
    - windows
created: 2026-12-08T20:45:08.733879Z
---

2026-12-08, rc.48 publish run 48153974255: signature-qa (windows) failed in 'Verify declared native signing status': UnicodeDecodeError cp1252 byte 0x9d, because the release notes contained typographic quotes. Workaround for rc.48: ASCII notes on the draft. Fix: read_text(encoding='utf-8') in scripts/release-signing-status.py (and any other read of candidate-notes.md), with a test using non-ASCII notes.
