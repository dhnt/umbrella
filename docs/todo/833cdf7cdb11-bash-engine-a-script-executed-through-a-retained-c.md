---
id: 833cdf7cdb11
kind: bug
title: 'bash engine: a #! script executed through a retained cwd sees the anchored /proc/self/fd/N path as $0; paths it derives break one process later'
seq: 4188
status: done
priority: p1
labels:
    - bash
    - interp
created: 2026-12-12T15:46:02.950983Z
assignee: claude-opus5.5-s838
sprint: 847
sprint_id: 11c7a64d-b824-508e-9e0c-bfde8db7e5e7
sprint_title: 'Inherited test failures: bash Bash# Go-interop suite and bashy pre-existing reds, all green'
closed: 2026-12-12T15:59:10.177722Z
closed_by: claude-opus5.5-s838
---

Found in the Sprint 227 self-build (bashy-based image): build-bashy-artifact.sh ran scripts/go-tool.sh as a program; interp/handler.go anchors the execve path to /proc/self/fd/<childFD>/scripts/go-tool.sh (retained cwd); the kernel hands that path to the #! interpreter as $0, so go-tool.sh computed root=/proc/self/fd/3 and its next exec of $root/bin/.tools/releaseeligibility-* failed ('fork/exec /proc/self/fd/3/...: no such file or directory'), fd 3 meaning something else in that process. Expected: $0 keeps the spelling the caller used (bash passes the path as given). Root cause first (when is lookupDir != hc.Dir and the anchor used for a path that has a stable name); fix in bash interp so a script's $0 never exposes the anchor. The build path now runs helper scripts through bashy (bashy commit after 5c...); that does not replace the engine fix.
