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
---
