---
id: f79c05a2a345
kind: bug
title: 'bashy git host fallback re-enters bashy without a bound: a PATH git that leads back to bashy recurses until the process limit kills it (fatal newosproc); add a re-entry guard and a nesting cap'
seq: 4200
status: todo
priority: p1
labels:
    - git
    - bashy
reporter: claude-opus5.5-s838
created: 2026-12-12T20:03:31.528222Z
sprint: 847
sprint_id: 11c7a64d-b824-508e-9e0c-bfde8db7e5e7
sprint_title: 'Inherited test failures: bash Bash# Go-interop suite and bashy pre-existing reds, all green'
---

Found 2026-12-12 on the gate host, rc.52 dist work. A release-build 'git' shim that exec'd 'bashy git' was first on PATH. 'bashy git -c log.showsignature=false log ...' is not served natively, so yoke/git/external.go runHost ran exec.LookPath("git"), found the shim, which ran bashy git again: unbounded recursion until the container hit its process limit and the Go runtime died with 'fatal error: newosproc' (errno=11), no message naming the loop. Owner (12-12): bashy should have a resource limit in place so such a recursion cannot crash. Fix: (1) runHost refuses when the resolved git is bashy itself or when it is already inside a host-git fallback (marker in the child env), exit 128 with cause + fix (put a real git first on PATH, or use a native form); (2) a general nesting cap for bashy front-door fallbacks that exec a PATH tool (depth counter in env, like BASHY_DELEGATE_DEPTH) with a loud error naming the chain. Tests: a PATH 'git' that re-enters bashy git fails fast with the named error, no crash.
