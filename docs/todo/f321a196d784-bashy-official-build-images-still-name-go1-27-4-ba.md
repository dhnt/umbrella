---
id: f321a196d784
kind: chore
title: 'bashy: official build images still name go1.27.4 (bashy-build image.lock, bashy-oci Containerfile)'
seq: 4161
status: done
priority: p2
labels:
    - bashy
    - release
created: 2026-12-12T08:50:48.119975Z
assignee: claude-opus5.5-s838
sprint: 847
sprint_id: 11c7a64d-b824-508e-9e0c-bfde8db7e5e7
sprint_title: 'Inherited test failures: bash Bash# Go-interop suite and bashy pre-existing reds, all green'
closed: 2026-12-12T17:07:25.152325Z
closed_by: claude-opus5.5-s838
---

The Sprint 838 Go 1.27.5 bump moved go.mod toolchains, productgo, the bash reviewed pin, yoke DefaultVersion and the scripts, but not the official build images: tools/bashy-build/Containerfile GO_VERSION and image.lock (rc.40, go1.27.4) and tools/bashy-oci/Containerfile (golang:1.27.4-bookworm). They change only through tools/bashy-build/build.sh (rolling: the previous release builds the next) on the gate host. rc.52's release build (release.yml) and the bash 5.3 gate (86/86 both modes) do not depend on them. Also: bashy tools/bashy-build/bashy_build_test.go fixtures follow image.lock.
