---
id: 92fbc7a92f37
kind: task
title: 'rc.52 security release: Go 1.27.5 toolchain + build image, go-jose v4.1.6, x/net v0.64.0, pkg/sftp v1.13.13, pion/dtls v3.1.14; remove the rc.51 vuln-ignore waivers'
seq: 4055
status: todo
priority: p0
labels:
    - security
    - release
created: 2026-12-11T05:57:21.15786Z
sprint: 838
sprint_id: 6b83289e-71d4-55cc-bc5d-b6ac241ab697
sprint_title: 'Tag/release change rc.52: Go 1.27.5 and patched dependencies, rc.51 advisory waivers removed, deploy preflight for required settings'
---

Owner decision 2026-12-10: ship rc.51 with the 2026-12-10 advisories waived (bashy vuln-ignore on release/v1.0.0-rc.51, commit 20c9958c), then start this immediately. Reachable at rc.51 (govulncheck v1.9.0, receipt on the gate host): GO-2026-6810 go-jose/v4 v4.1.5->v4.1.6; GO-2026-7037/7038/7039/7049/7051/7052 stdlib go1.27.4->go1.27.5 (7051 also golang.org/x/net v0.62.0->v0.64.0); GO-2026-7077 pkg/sftp v1.13.10->v1.13.13; outpost: GO-2026-7040/7056/7057/7066/7068/7069 pion/dtls/v3 v3.1.4->v3.1.14. Work: (1) Go 1.27.5: bashy go.mod toolchain line, tools/bashy-build/build.sh new image + image.lock, the productgo overlay's pinned source hash, gate-lane Go; yoke/outpost/ycode toolchain lines; (2) module bumps in yoke, bashy (root + nested modules), outpost, ycode; pin cascade; (3) empty vuln-ignore; (4) full gates + receipt; rc.52 release. Also check cloudbox for the same advisories.
