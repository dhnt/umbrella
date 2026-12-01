---
id: 8635d6757a7c
kind: task
title: 'Free path first use is heavy: on a fresh HOME, ''bashy opencode'' first downloads a Go toolchain and compiles the optional/opencode adapter from the release source, then downloads opencode. It works (rc.42 candidate, 2026-12-01: Linux, macOS) but costs minutes and a large download before the first answer. Options: ship prebuilt optional adapters with the release, or dispatch the opencode shortcut in-process (internal/agentos/toolshortcut.go already carries the same logic).'
seq: 3423
status: todo
priority: p1
labels:
    - onboarding
created: 2026-12-01T18:43:00.630766Z
sprint: 770
sprint_id: 197a5dd2-41c4-5e21-a619-fb8dc8667075
sprint_title: 'Easy onboarding P0: free first agent and one kb everywhere (ai.dhnt.io/kb = bashy kb = GitHub = local)'
---
