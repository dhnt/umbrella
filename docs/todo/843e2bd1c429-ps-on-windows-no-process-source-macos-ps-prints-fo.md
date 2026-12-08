---
id: 843e2bd1c429
kind: bug
title: 'ps on Windows: no process source; macOS ps prints - for CPU time'
seq: 3848
status: done
priority: p1
labels:
    - applet
    - windows
    - macos
created: 2026-12-08T17:13:47.937369Z
closed: 2026-12-08T17:51:01.804519Z
---

Follow-up to f03cd896 (2026-12-08). Windows still answers that live process inspection is supported only on Linux (process_other.go), while Windows is a shipping target. macOS kinfo_proc has no CPU time, vsz or wchan; TIME prints "-". Reference: coreutils cmds/ps and docs/posix-interface-audits/ps-issue758.md.

Root cause (coreutils product defects): a source bisect traced the Windows rejection to 85d8d430, which put Windows behind the unsupported-source stub ahead of its existing portable enumerator. TestPSLiveWindowsEnumeratorOwnProcess belongs on Windows CI; the macOS dev box can cross-vet it but cannot execute it. A source bisect traced missing macOS CPU data to 19b6077d, which populated kinfo_proc fields and never queried task CPU time. TestPSLiveDarwinEnumeratorOwnProcess reproduced the missing field with CGO_ENABLED=0 on the macOS dev box. A separate cgo-free SYS_PROC_INFO probe returned PROC_PIDTASKINFO for its own PID.


Fixed 2026-12-08 in coreutils (ls closed pipe 6ca421d4 lineage; ps Windows source and macOS CPU time 09fb024f lineage, rebased). Root causes in the commit messages: ls since a5f14fc1 (sticky writer did not classify a closed pipe); ps Windows since 85d8d430 (unsupported-platform stub); macOS CPU time not queried in 19b6077d. Tests and scripts/crossvet.sh pass. The broader sweep of other applets without the closed-pipe check is listed in the run, not changed.
