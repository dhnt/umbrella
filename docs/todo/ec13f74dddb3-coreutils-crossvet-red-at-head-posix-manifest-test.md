---
id: ec13f74dddb3
kind: bug
title: 'coreutils crossvet red at HEAD: posix_manifest_test fails (alias: shell routing evidence is unavailable or unfocused)'
seq: 3850
status: todo
priority: p1
labels:
    - release
    - posix
created: 2026-12-08T17:13:48.707687Z
---

2026-12-08, dev box, coreutils abfd1572 clean worktree: 'py -m unittest scripts/posix_manifest_test.py' => FAILED (failures=31, errors=8); first error 'alias: shell routing evidence is unavailable or unfocused' (scripts/posix_manifest.py:698). The manifest points at shell-routing evidence in the sibling bashy repo that no longer resolves. crossvet stops there (set -e), so its cross-OS go vet never runs. The umbrella hooks path does not run crossvet on push, so this went unnoticed. Root cause first: which bashy evidence path or test ID moved, and since which bashy commit.
