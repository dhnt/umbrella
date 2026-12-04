---
id: 1493782b6fc0
kind: feature
title: 'G1: gomod fence verbs to download a module and print its directory'
seq: 885
status: done
priority: p1
labels:
    - shapeware
created: 2026-11-29T10:22:43.771793Z
weave: 179
assignee: codex-s757-manager
sprint: 757
sprint_id: 3b19c509-5667-5d5b-9128-8d5b5683cc72
sprint_title: bashy dogfood fixes and one shaping workflow (consolidates 748, 751, 753, 755)
closed: 2026-12-04T06:52:55.013165Z
closed_by: codex-s757-manager
---

Problem: the gomod fence has only tidy, build, vet, test and run, so a script that is not Go cannot reach a dependency pinned in its fenced go.mod. Behaviour: two verbs with declared effects, one that downloads the required modules and one that prints a module's directory. Verification: a one-file app with a gomod fence reads a file from a pinned module; unit test on the verb table; calling them under a read-only guard is denied with 126. Source: docs/sprint-754-report.md, gaps found.

Manager rework acceptance. Start a private Bashy worktree at the FETCHED PUBLIC origin/main (at least c06ae996); the umbrella gitlink 6c5453df is stale, and its clone origin can point to the stale local checkout. Inspect refs/salvage/s757-g1-attempt2 in the shared Bashy object store as a reference. Both earlier worker commits 95f104bf and 89653853 are rejected. In BOTH download and dir include the actual -overlay {overlay} flag in addition to -modfile {file}. Without it Go cannot see the virtual go.mod from a fresh working directory outside every Go module. Keep net and write effects for both verbs. Add a regression on both argv overlay pairs, a functional one-file test with a local pinned fixture outside a module, and two independent read-only exit 126 checks. Do not publish, stage pins or commit documentation-only placeholders. Request manager's coordinated test host, no dev-host builds.

Functional gate detail: use a fresh empty GOMODCACHE and file-only local GOPROXY with the pinned toolchain. Bare go mod download can return 0 yet leave go list -m -f {{.Dir}} empty; an explicit all or module target materializes the file in the independent probe. Assert a nonempty dependency directory, read exact pinned README bytes, and check that the fresh caller directory has no generated module files.

## Sprint 757 outcome

Accepted at Bashy 175b06b1792761ff0aa87339f1a163dd3f357596 with Yoke 8caad09a, published through umbrella ce20e43bf. The approved unprivileged Linux gate verified that a gomod fence in a fresh caller directory read the pinned README and that the read-only guard denied each new verb with exit 126. The verb-table regression passed. The private test cache uses `GOFLAGS=-modcacherw` so the fixture can remove its extracted module files.

Shared Bashy gate evidence SHA-256 `e6c471e3890e83b7f35b8329bca3a3a93f16245b55ee9ff5359ca139a9915a64`.
