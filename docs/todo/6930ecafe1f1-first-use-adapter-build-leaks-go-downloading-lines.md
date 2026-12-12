---
id: 6930ecafe1f1
kind: bug
title: 'First-use adapter build leaks ''go: downloading'' lines to stderr (tour advanced/builder red on macOS and Windows)'
seq: 4144
status: assigned
priority: p1
labels:
    - bashy
    - tour
    - release
created: 2026-12-12T04:37:59.653261Z
assignee: codex-gpt6.2-sol
sprint: 838
sprint_id: 6b83289e-71d4-55cc-bc5d-b6ac241ab697
sprint_title: 'rc.52: validate the dhnt/bashy rename and the shaping route in a release; Go 1.27.5, patched modules, no waived advisories'
---

Tour run 48930552695 against rc.51 (bashsharp/tour, owner: fix the tour, red since 2026-10-30): advanced/builder fails on macos host/stripped and windows host/stripped only because the transcript gains ~70 'go: downloading ...' lines from the first 'bashy zig' call (the adapter is compiled on first use). Source: bashy internal/agentos/adapter_dispatch.go runCommandAdapter: for buildsGo adapters stderr is buffered and replayed in full on success (line ~388), so build noise is mixed with the adapter's own stderr. Fix so a successful first-use build is silent (build output shown only when the build fails, with the cause and fix as today), while the adapter's own stderr still reaches the caller unchanged. Test with a fake adapter whose build prints download lines.
