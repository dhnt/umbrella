---
id: 10de90b43b37
kind: feature
title: Connect browser Bashy to a remote Cloudbox account
seq: 3693
status: todo
priority: p3
labels:
    - browser
    - cloudbox
created: 2026-12-05T14:02:15.344432Z
sprint: 796
sprint_id: 7f0ecf37-42b7-56fa-ad13-bdbd95459272
sprint_title: Run Bashy in the browser with Bash, Bash# and yoke
---

Reuse the existing Cloudbox account and session flow for the browser shell. Let the user choose a Cloudbox endpoint, sign in, see the active account and connection status, and sign out. Use the public Cloudbox wire contract and the existing service transport where suitable. This is a user session from a browser, with the shell and command dispatch running in the Wasm worker.

Acceptance: automated browser coverage signs in to a test Cloudbox, invokes a harmless authenticated account or capability lookup from xterm.js, and verifies sign-out and an expired or rejected session. Local shell commands still work when the endpoint is offline.

Rescope 2026-12-05: starts only after the four local-shell stories are accepted and the spike is kept. If the spike misses its size budget and is dropped, this story is closed with it or refiled against a plain signed-in page.
