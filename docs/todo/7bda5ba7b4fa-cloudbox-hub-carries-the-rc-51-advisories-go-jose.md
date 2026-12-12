---
id: 7bda5ba7b4fa
kind: task
title: 'cloudbox hub carries the rc.51 advisories: go-jose v4.1.4, pion/dtls v3.1.4, x/net v0.62.0 (and x/net v0.33.0 in script/otlp-receiver)'
seq: 4146
status: todo
priority: p1
labels:
    - security
    - hosted
created: 2026-12-12T04:42:06.535674Z
sprint: 838
sprint_id: 6b83289e-71d4-55cc-bc5d-b6ac241ab697
sprint_title: 'rc.52: validate the dhnt/bashy rename and the shaping route in a release; Go 1.27.5, patched modules, no waived advisories'
---

Found by the Sprint 838 check (story 92fbc7a9: 'cloudbox checked for the same advisories'), 2026-12-11. Fixed versions: go-jose v4.1.6, pion/dtls v3.1.14, golang.org/x/net v0.64.0, Go 1.27.5. A plain go get of those in hub/ also lifts k8s.io/api, apimachinery and client-go from v0.35.1 to v0.36.2, after which go mod tidy fails on the k3s module path (k3s-io/k3s v1.21.9 declares github.com/rancher/k3s). Do the bump keeping the k3s/k8s graph pinned (exclude or replace as the hub's go.mod already does for k3s, or bump only the vulnerable modules with -u=patch), build on a Linux venue, run the hub's gates, merge to dev, ship with the next hosted release train (no deploy per sprint). Not a blocker for the bashy/outpost rc.52 release.
