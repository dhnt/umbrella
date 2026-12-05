---
id: 5b60661bde0a
kind: feature
title: List and read authorized Google Drive files from browser Bashy
seq: 3697
status: todo
priority: p2
labels:
    - browser
    - gdrive
created: 2026-12-05T14:02:17.651597Z
sprint: 796
sprint_id: 7f0ecf37-42b7-56fa-ad13-bdbd95459272
sprint_title: Run Bashy in the browser with Bash, Bash# and yoke
---

Reuse the existing drive service door or gateway and its account authorization. Make the browser command invoke that service from the local shell. Use the smallest scopes that support listing and reading the authorized fixture files.

Acceptance: from xterm.js, list files in an authorized Google Drive folder and read a fixture file. Automated browser tests cover the result and the disconnected or denied account path without a real Drive account. Upload, delete, and sync are outside this story.
