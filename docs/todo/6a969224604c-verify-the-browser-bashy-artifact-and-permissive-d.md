---
id: 6a969224604c
kind: test
title: Verify the browser Bashy artifact and permissive dependency set
seq: 3692
status: todo
labels:
    - browser
    - wasm
created: 2026-12-05T13:56:00.413815Z
sprint: 796
sprint_id: 7f0ecf37-42b7-56fa-ad13-bdbd95459272
sprint_title: Run Bashy in the browser with Bash, Bash# and yoke
---

Exercise the built static assets in desktop Chromium. Cover one Bash command sequence, one Bash# script, a pipeline, interactive xterm.js input and interrupt, and the selected yoke command from the same workspace. Record the Wasm transfer size and cold start to prompt using the built artifact. Audit linked code and shipped browser assets for permissive licenses, retaining required notices.

Acceptance: one automated browser smoke run exercises the end-to-end path using the real built artifact, and dependency evidence covers the distributed runtime, assets and linked commands. Linux guests and non-permissive browser runtimes may be cited in research notes only.
