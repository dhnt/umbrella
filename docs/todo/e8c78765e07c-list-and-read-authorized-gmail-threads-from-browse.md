---
id: e8c78765e07c
kind: feature
title: List and read authorized Gmail threads from browser Bashy
seq: 3696
status: todo
priority: p2
labels:
    - browser
    - gmail
created: 2026-12-05T14:02:17.07637Z
sprint: 796
sprint_id: 7f0ecf37-42b7-56fa-ad13-bdbd95459272
sprint_title: Run Bashy in the browser with Bash, Bash# and yoke
---

Reuse the existing email service door or gateway and its account authorization. Make the browser command invoke that service from the local shell. Use read scopes for the first Gmail workflow and keep provider credentials out of shell output and workspace state.

Acceptance: from xterm.js, list authorized fixture Gmail threads and open one thread. Automated browser tests cover the result and the disconnected or denied account path without a real mailbox. Sending email is outside this story.
