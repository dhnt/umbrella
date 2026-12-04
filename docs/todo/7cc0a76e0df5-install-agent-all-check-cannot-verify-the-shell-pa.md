---
id: 7cc0a76e0df5
kind: bug
title: 'install-agent --all --check cannot verify the shell part on native Windows: the shim is a POSIX script'
seq: 3568
status: todo
priority: p1
created: 2026-12-04T14:48:32.724823Z
---

Found by Sprint 785 R4 (bashy efb22efc): on Windows the bashy-only case skips the final --check when ~/.bashy/shims/bash exists, because the checker launches the POSIX shim directly. Worker's claim, not yet reproduced on the Windows host. Windows native first: either the shim or the checker must work natively. Until fixed the skip hides it.
