---
id: 585592f1d418
kind: bug
title: bashy browser probe leaves headless Chrome running for days; it steals the person's Chrome from the Dock
seq: 3846
status: todo
priority: p1
labels:
    - browser
    - macos
created: 2026-12-08T17:06:11.321492Z
---

2026-12-08, dev box (macOS): two headless Chromes, --remote-debugging-port=9333 (user-data-dir under /tmp, bashy-browser-probe-9333-*, up 3d19h) and 9222 (Caches/bashy/browser-probe-9222, up 7d12h), outlived whatever started them. While they ran, the person could not bring their own Chrome to the front: macOS treats the headless instance as the running Google Chrome app. Killed by hand on the owner's request. Root cause to find: which bashy path starts the probe (browser probe / live mode) and why it is not stopped or reaped (no owner process, no idle timeout). Fix direction: probes stop with their caller or after an idle timeout, and a probe never runs under the person's own Chrome app identity unnoticed.
