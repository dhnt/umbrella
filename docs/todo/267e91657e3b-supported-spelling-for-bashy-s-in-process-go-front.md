---
id: 267e91657e3b
kind: enhancement
title: Supported spelling for bashy's in-process go front door; Windows starter checks
seq: 3980
status: todo
priority: p2
labels:
    - cli
    - windows
    - examples
created: 2026-12-10T15:17:27.085176Z
---

Review of Sprint 824 S11: the starters' checks/go.bsh run BASHY_ADAPTER_INPROC=1 bashy go, which is internal adapter plumbing (internal/agentos/adapter_dispatch.go), not a documented spelling; agents copy starters, so give the in-process go front door a supported spelling and use it there. On Windows the check's ln -s "$BASH" .../bashy has no .exe (exec.LookPath will not find it), needs symlink privilege, and builds PATH with ':'. Validate the five starters' checks (and calendar's, see ac8f2456) on the Windows host or make the check portable.
