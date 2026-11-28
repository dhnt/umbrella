---
id: 936f3ad394b3
kind: performance
title: First bashy run in a fresh HOME unpacks ~100 MB of adapter cache (~1 GB peak RSS, 2.4 s idle, 3-10 s under load)
seq: 879
status: todo
priority: p2
labels:
    - startup
created: 2026-11-28T22:05:21.620538Z
---

Measured 2026-11-28 by the TestToolShortcutE2E root-cause work (todo 90b284609cab, bashy 11326b0a) on the Windows test host's Linux lane. The first bashy invocation in a fresh HOME unpacks about 100 MB of adapter cache under XDG_CACHE_HOME, peaking near 1 GB RSS: 2.4 s idle, 3-10 s under load; later calls take under 1.2 s. Every fresh agent sandbox pays this, and concurrent first runs unpack the same cache in parallel. It is relevant to Sprint 749: the core should not pay for optional adapters, so it should unpack lazily, per adapter, on first use. Root-cause and measure before any change.
