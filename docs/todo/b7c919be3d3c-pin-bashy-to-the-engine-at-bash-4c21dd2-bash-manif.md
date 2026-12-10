---
id: b7c919be3d3c
kind: chore
title: Pin bashy to the engine at bash 4c21dd2 (Bash# manifest fence fix) and drop the workaround in examples/freehand
seq: 4038
status: todo
priority: p1
labels:
    - pins
created: 2026-12-10T23:31:59.816965Z
---

Sprint 836 landed the Bash# manifest fence fix on the engine's main branch (bash 4c21dd2). bashy main still pins bash 9b47c19 in go.mod, in eight nested go.mod files (tools/verifyhost, tools/releaseeligibility, yoke, optional, custom, toolchain, examples/local-knowledge/kb-ui) and in internal/agentos/src_mount.go (srcModulePins, the sh row). Until the pin moves, bashy does not have the fix. Do it with bashy mod sync under a pin claim, the release manager's timing, and a build plus targeted tests on the gate host. Then examples/freehand can call the fence directly (fh.run with array arguments as a statement) in place of reading BASHPP_FENCE_FILE and calling uv itself; regenerate the embedded mirror in the same commit. Verified already on the gate host: a bashy built against 4c21dd2 runs the real script.
