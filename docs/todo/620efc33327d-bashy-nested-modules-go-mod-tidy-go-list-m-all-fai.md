---
id: 620efc33327d
kind: bug
title: 'bashy nested modules: go mod tidy / go list -m all fail standalone (missing yoke/pkg/oci and filebrowser replaces)'
seq: 3765
status: done
priority: p2
labels:
    - bashy
    - build
reporter: claude-opus5.5
created: 2026-12-06T16:22:49.601055Z
closed: 2026-12-06T16:24:34.258424Z
---

Found 2026-12-06 during the coreutils abfd1572 pin bump (todo 2728cbc1): GOWORK=off go mod tidy and go list -m all fail in seven bashy nested modules, so a pin bump cannot tidy them and their go.sum has to be patched by hand.

Failing (identical at bashy cf70758e, before the bump, and at dc6226bb after):
- custom, optional, toolchain: github.com/qiangli/yoke/pkg/oci@v0.0.0-00010101000000-000000000000: unknown revision.
- examples/desk, examples/local-knowledge/kb-ui, tools/releaseeligibility, tools/verifyhost: github.com/gtsteffaniak/filebrowser/backend@v0.0.0-20261113140828-88b90a50350d: unknown revision.
GOWORK=off go build ./... passes in all seven (graph pruning never loads those requirements), so shipped binaries are unaffected.

Cause (classified: build-configuration defect, product side): yoke's go.mod requires yoke/pkg/oci at the zero version satisfied by a local replace (=> ./pkg/oci, since the yoke split 2854c03c, 2026-09-17) and filebrowser/backend at a fork-only revision satisfied by a replace to qiangli/filebrowser-quantum/backend (since yoke dead1ea3, 2026-11-13). Go ignores replace directives in dependencies, so every consumer must repeat both. bashy root and bashy/yoke do; each failing nested module lacks one.

Fix: add the missing replace line(s) in each module, the same versions as bashy root, then GOWORK=off go mod tidy + go list -m all + go build ./... per module.

Resolved 2026-12-06 (claude-opus5.5): bashy 74872b3d adds the missing replaces; all nine bashy modules pass GOWORK=off go list -m all, the seven also tidy/build/vet. Note: examples/desk also lacked the yoke/pkg/core replace (hidden behind the filebrowser error).
