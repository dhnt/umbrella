---
id: 6a969224604c
kind: test
title: Verify the browser Bashy artifact and permissive dependency set
seq: 3692
status: wontfix
priority: p2
labels:
    - browser
    - wasm
created: 2026-12-05T13:56:00.413815Z
sprint: 796
sprint_id: 7f0ecf37-42b7-56fa-ad13-bdbd95459272
sprint_title: Run Bashy in the browser with Bash, Bash# and yoke
closed: 2026-12-06T08:13:30.724034Z
---

Exercise the built static assets in desktop Chromium. Cover one Bash command sequence, one Bash# script, a pipeline, interactive xterm.js input and interrupt, and the selected yoke command from the same workspace. Record the Wasm transfer size and cold start to prompt using the built artifact. Audit linked code and shipped browser assets for permissive licenses, retaining required notices.

Acceptance: one automated browser smoke run exercises the end-to-end path using the real built artifact, and dependency evidence covers the distributed runtime, assets and linked commands. Linux guests and non-permissive browser runtimes may be cited in research notes only.

Rescope 2026-12-05:
- Size budget: the compressed Wasm transfer is at most 15 MB and cold start to prompt is at most 5 s on the gate host. A miss fails the story; the record names the largest linked packages so the next cut is known. The numbers are a first budget set without a measurement and may be amended once, with the reason on the card, after the first real build.
- Regression: the sealed both-mode Bash gate stays 86/86 with the same fixture names on the candidate that carries the js/wasm files.
- Venue: the Chromium run happens on the gate host, never on the dev box.

Closed wontfix 2026-12-06 (owner decision): a shell running in the browser adds little to the primary goal, software shaping. An account with no outpost is already served by the hosted route and the trove (Sprint 691). Source findings from the review stay in this file for any later revisit.
