---
id: 5d4475aa99f5
kind: bug
title: 'Windows: bashy panics ''ended up with a non-nil exitStatus.err but a zero exitStatus.code'' when an external command fails (ssh login shell)'
seq: 4064
status: todo
priority: p1
labels:
    - windows
    - interp
created: 2026-12-11T06:50:27.054038Z
---

Seen 2026-12-10 during rc.51 Windows QA on the gate host's Windows side: the ssh login shell is a local dev bashy (version string 'bashy', no release); running 'powershell -File <missing path>' (powershell exits nonzero) panicked in github.com/qiangli/bash/interp.(*Runner).Run (api.go:3869) via bashsharp cli.run (main.go:3091): 'panic: ended up with a non-nil exitStatus.err but a zero exitStatus.code'. Expected: the external command's nonzero status. Root cause first (exec handler on Windows returning an error with exit code 0?), then check whether the released rc.51 bashy.exe reproduces it.
