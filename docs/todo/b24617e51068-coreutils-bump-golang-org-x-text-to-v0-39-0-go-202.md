---
id: b24617e51068
kind: bug
title: 'coreutils: bump golang.org/x/text to >= v0.39.0 (GO-2026-5970) with its next change'
seq: 3881
status: todo
priority: p2
labels:
    - coreutils
    - security
    - deps
created: 2026-12-09T10:33:59.70737Z
---

2026-12-09 P layer-1 govulncheck (go1.27.4 build): coreutils standalone requires golang.org/x/text v0.38.0; GO-2026-5970 (infinite loop on invalid input) is reachable via cmds/awk/awk.go:182 runWithLocales -> collate.New -> norm.Form. Shipped binaries are NOT affected: bashy, outpost, ycode, yoke and bashsharp resolve x/text v0.44.0 by MVS. Only standalone coreutils builds are. Fix: go get golang.org/x/text@latest in coreutils with its next commit (avoids a pin cascade with no binary change before rc.49).
