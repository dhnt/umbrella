---
id: c5d51a82b0e9
kind: feature
title: Build selected yoke commands into browser Bashy
seq: 3691
status: wontfix
priority: p2
labels:
    - browser
    - wasm
created: 2026-12-05T13:55:59.869523Z
sprint: 796
sprint_id: 7f0ecf37-42b7-56fa-ad13-bdbd95459272
sprint_title: Run Bashy in the browser with Bash, Bash# and yoke
closed: 2026-12-06T08:13:28.121866Z
---

Add a browser build target that builds and registers an explicit yoke command allowlist in the same Wasm artifact. Use existing command names and in-process package entry points. Start with command discovery for the compiled registry and one existing local yoke-backed verb, with ast symbols on an imported source fixture as the first candidate. Link only what those routes need. Keep host adapters, services and package-wide feature expansion out of this first build.

Acceptance: the browser build is reproducible from the repository's build entry point. Its command discovery lists what this profile actually serves, and the selected yoke command produces the expected result from the terminal using the browser-local workspace. No subprocess or network dependency participates in command execution.

Closed wontfix 2026-12-06 (owner decision): a shell running in the browser adds little to the primary goal, software shaping. An account with no outpost is already served by the hosted route and the trove (Sprint 691). Source findings from the review stay in this file for any later revisit.
