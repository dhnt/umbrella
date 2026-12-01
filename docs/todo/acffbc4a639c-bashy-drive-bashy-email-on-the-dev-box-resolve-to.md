---
id: acffbc4a639c
kind: task
title: bashy drive / bashy email on the dev box resolve to examples/service-door/service-door.bsh under a deleted temporary source dir (/var/folders/.../tmp.*/src/bashy), so they fail with No such file. Default commands appear registered from a temporary source checkout instead of the release source pin under BASHY_HOME. Root-cause before fixing (which install/defaults run registered them, and why from a temp dir); a registered command must point at the persistent source pin.
seq: 3420
status: todo
priority: p2
labels:
    - bug
created: 2026-12-01T18:42:16.263205Z
---
