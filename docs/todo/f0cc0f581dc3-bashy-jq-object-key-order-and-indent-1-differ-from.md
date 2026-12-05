---
id: f0cc0f581dc3
kind: bug
title: 'bashy jq: object key order and --indent -1 differ from jq 1.7'
seq: 3710
status: todo
priority: p3
labels:
    - jq
created: 2026-12-05T18:08:50.13736Z
---

Follow-up of 1c027053 (2026-12-05). (1) bashy jq always sorts object keys (gojq maps marshal sorted); jq 1.7 keeps input order unless -S. Example: jq -nc '{z:1,a:2}' gives {"z":1,"a":2} in jq 1.7.1, {"a":2,"z":1} in bashy jq. Pre-existing, not introduced by the flag work. (2) --indent -1 is refused (exit 2, 'integer from 0 through 7'); jq 1.7.1 accepts -1. Source: yoke cmds/jq/flags.go, jq.go writeValue.
