---
id: 1ad1b46c343b
kind: feature
title: 'ID.10 vendor agent tools provisioned without a package manager: zcode is built from pinned source with pnpm today'
seq: 4187
status: todo
priority: p3
labels:
    - independence
    - fleet
    - zcode
created: 2026-12-12T15:41:10.62974Z
sprint: 850
sprint_id: b3097b4a-b0a6-59e5-ba79-c963a92a0639
sprint_title: 'The Independence Day: dhnt/bashy as a closed system that builds itself and creates and shapes apps with no external tool, package, module or source'
---

Owner 2026-12-12 accepted building zcode's CLI (zai-org/ZCode apps/zcode-cli) from pinned source (yoke c8a9608e). The build runs pnpm install --frozen-lockfile with a pinned Node: a third-party package manager in vendor-tool provisioning (L2). Way out: vendor the CLI's JavaScript dependencies as source in the closure and build with bashy's own toolchain, or take a CLI binary when Z.ai ships one. Same class as ID.9 (meet SPA).
