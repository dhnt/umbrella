---
id: 4f5b8b854de8
kind: requirement
title: Chat latency budget and wait wake-up across hub instances
seq: 3892
status: todo
priority: p2
labels:
    - chat
    - hosted
    - perf
created: 2026-12-09T14:11:54.773163Z
---

Proposals H1 and H2b in docs/design-chat-responsiveness-no-satellite.md. Proposed budget, like today's 3 s: post accepted within 1 s, a waiting reader woken within 1 s of a post, measured in sandbox e2e with fake vendor clients. The wait signal must reach readers on any hub instance (circle affinity or a shared signal) before beta load. Needs the owner's go on the numbers.
