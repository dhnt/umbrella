---
id: 844403e3505a
kind: bug
title: Shape checks can overwrite the host's adapter and tool caches
seq: 3979
status: todo
priority: p2
labels:
    - security
    - shaping
created: 2026-12-10T15:17:26.84943Z
---

Review of Sprint 824 S11 (yoke 6cc656ae): checkEnv hands a contained check the host's BASHY_ADAPTER_CACHE, as it already did BASHY_BIN_CACHE. Process-level containment does not confine writes (pkg/shape/contain/contain.go), although verify.go's doc says cwd-only writes, so candidate code run by a check (go test) can replace binaries the host later executes, and a check on a skewed bashy can rebuild adapters over the host's (the adapter scripts' -nt rebuild). Give checks a per-clone copy-on-use cache or verify adapter and toolchain hashes before the host executes them, and correct the verify.go doc.
