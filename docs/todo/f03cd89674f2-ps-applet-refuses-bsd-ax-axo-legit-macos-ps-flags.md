---
id: f03cd89674f2
kind: bug
title: ps applet refuses BSD -ax / -axo (legit macOS ps flags)
seq: 3847
status: done
priority: p0
labels:
    - applet
    - macos
created: 2026-12-08T17:06:11.670385Z
closed: 2026-12-08T17:13:47.142221Z
---

2026-12-08: an agent ran 'ps -axo pid,ppid,etime,command' and 'ps -ax' on macOS; bashy's pure-Go ps answered 'unknown shorthand flag: x'. Both are documented BSD ps forms (macOS ps(1): -a, -x, -o). Agents-are-the-customer rule: fix the applet, with a test per flag against the documented behaviour (-a all users' processes with a terminal, -x include processes without a controlling terminal, combined -ax/-axo).


Fixed 2026-12-08 in coreutils 19b6077d and 7f9dbe51. Root cause: the -x rejection was a deliberate Issue 7 scope note (ps-issue758 audit), not a conformance requirement; separately the applet had no macOS process source at all (process_other.go: "supported only on Linux") while shadowing the host ps. Now: macOS source (kinfo_proc + kern.procargs2, no cgo), -x as a documented BSD/procps extension (no invented long name), "command" as the spelling of args, quiet exit on a closed pipe. Verified: go test ./cmds/ps (incl. live macOS test), GOOS windows/linux/darwin vet, and the exact agent commands through a workspace-built bashy. Reaches the installed bashy with the next pin cascade (rc.48 C3).
