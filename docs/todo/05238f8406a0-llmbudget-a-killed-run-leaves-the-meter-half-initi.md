---
id: 05238f8406a0
kind: bug
title: 'llmbudget: a killed run leaves the meter half-initialized and every later call refuses (''initialized meter missing; refusing empty reset'')'
seq: 4052
status: todo
priority: p2
labels:
    - robustness
    - llmbudget
created: 2026-12-11T04:57:30.700911Z
---

Seen in the rc.51 official-image dag test (bashy 604e34c8, 2026-12-10, gate host): TestAgenticExampleProductEntries/native_command was killed (signal: killed after 18.5 s on a loaded lane), and every later subtest in the same package failed with 'llmbudget: initialized meter missing; refusing empty reset' (exit 75 / 1). The package passed twice on rerun at the same commit in the same image (3.0 s, 2.9 s), so the release gate failure was timing; the cascade itself is a robustness defect: a process killed mid-initialization leaves state that refuses all later calls until cleared by hand. Root cause first (where the meter marker is written vs the meter file), then make initialization atomic or recoverable.
