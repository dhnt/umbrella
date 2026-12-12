---
id: 48a0f9d7cffc
kind: bug
title: 'bashy git: global -c name=value refused natively (needs host Git); Go''s VCS stamping uses it'
seq: 4201
status: todo
priority: p0
labels:
    - git
    - applet-flag
reporter: claude-opus5.5-s838
created: 2026-12-12T20:03:31.90529Z
sprint: 847
sprint_id: 11c7a64d-b824-508e-9e0c-bfde8db7e5e7
sprint_title: 'Inherited test failures: bash Bash# Go-interop suite and bashy pre-existing reds, all green'
---

Go's VCS stamping runs 'git -c log.showsignature=false log -1 --format=%H:%ct'. bashy git answers '"-c" needs host Git'. -c name=value is documented git (git(1) OPTIONS). Native support: apply -c pairs as per-invocation config overrides for the native handlers (at least read-only keys; log.showsignature is a no-op since bashy git does not verify signatures). Tests per real git's documented behaviour. rc.52 works around it in scripts/dist.py GIT_SHIM; remove the -c drop there once fixed.
