---
id: 843e2bd1c429
kind: bug
title: 'ps on Windows: no process source; macOS ps prints - for CPU time'
seq: 3848
status: todo
priority: p1
labels:
    - applet
    - windows
    - macos
created: 2026-12-08T17:13:47.937369Z
---

Follow-up to f03cd896 (2026-12-08). Windows still answers 'live process inspection is supported only on Linux' (process_other.go), while Windows is a shipping target. macOS kinfo_proc has no CPU time, vsz or wchan; TIME prints '-' (proc_pid_rusage / proc_pidinfo would give them, need a cgo-free syscall path). Reference: coreutils cmds/ps, docs/posix-interface-audits/ps-issue758.md.
