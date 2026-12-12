---
id: 99a3b9c6beab
kind: refactor
title: 'S227 the bashy way: the self-build path as dag.md targets with Bash# fenced code, not chains of sh scripts'
seq: 4189
status: todo
priority: p2
labels:
    - bashy
    - build
    - independence
created: 2026-12-12T15:46:03.446057Z
sprint: 227
sprint_id: cc25b800-fc53-5591-affd-5068d8bb3c26
sprint_title: 'Bashy is all you need — a simple offline bashy image: download bashy, bashy image build, bashy podman run your Bash# script with --network=none, on every OS'
---

Owner 2026-12-12: 'keep in mind the build should use bash# fenced code dag.md etc the bashy way'. Today the roll, dist and receipt run chains of POSIX sh scripts (tools/bashy-build/build.sh and run.sh, scripts/build-bashy-artifact.sh, go-product.sh, go-tool.sh, dist.sh, local-release-gate.sh, fetch-signed-runner.sh, govulncheck-release.sh) plus Python (dist.py). Move them to dag.md targets (Bash#, with go fences where logic belongs in Go), run by bashy dag; no #! script chains, no /bin/sh semantics. Pairs with Sprint 850 ID.3 (Python out).
