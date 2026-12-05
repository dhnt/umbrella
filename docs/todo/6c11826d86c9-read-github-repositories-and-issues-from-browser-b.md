---
id: 6c11826d86c9
kind: feature
title: Read GitHub repositories and issues from browser Bashy
seq: 3695
status: todo
priority: p2
labels:
    - browser
    - github
created: 2026-12-05T14:02:16.49775Z
sprint: 796
sprint_id: 7f0ecf37-42b7-56fa-ad13-bdbd95459272
sprint_title: Run Bashy in the browser with Bash, Bash# and yoke
---

Expose a local browser-profile command for GitHub. Reuse an existing GitHub connector or API adapter with a browser-compatible service transport. Use the existing authenticated gateway path if browser-origin requests are unavailable. Request only permissions needed for the tested read operations.

Acceptance: from xterm.js, list authorized repositories and read an issue from a test repository. Cover invalid authorization and a denied repository through a fixture service. GitHub writes and native git execution are outside this story.
