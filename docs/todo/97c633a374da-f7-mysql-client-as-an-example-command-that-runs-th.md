---
id: 97c633a374da
kind: feature
title: 'F7: mysql client as an example command that runs the host''s own client'
seq: 898
status: wontfix
priority: p3
labels:
    - mcp
reporter: claude-fable5.2
created: 2026-11-29T11:49:45.007349Z
sprint: 756
sprint_id: 7890e2f6-a70b-5111-9008-9ca57a43d8eb
sprint_title: 'bashy front door: any popular MCP server, skill or tool through one toolbox'
closed: 2026-11-30T03:06:58.035058Z
---

Won't do (owner 2026-11-29): mysql is a row of the A1 run, not a story. Delivery (owner ruling 2026-11-29): a custom command under bashy/examples, a Bash# skill-script with a Go fence and its own go.mod where it needs Go, registered with bashy commands add; every tool it reaches stays external (executed or connected, never linked into bashy); no change to core Go unless the example cannot do it, and then stop and ask first. Problem: MySQL is in the top 50 and bashy mysql ends in not-found, while Postgres, MongoDB, Valkey and Snowflake already have a client. Code inspected 2026-11-29 at yoke ec4e0cd3: psql, mongosh, valkey-cli and snow are registered in core (external/registry/dataclients.go and external/dataclients/dataclients.go) as tier-6 host-only externals with no managed download; each uses the client already on the host and otherwise prints an install hint. Behaviour: an example that registers mysql with bashy commands add as an exec of the host's own client, accepting a MariaDB client under the same name where that is what the host has, with declared effects and an install hint when no client is found; the client is GPL-licensed, so it is referenced and never downloaded or vendored. No row is added to the core tables. Postgres needs no change: psql is already registered. Verification: bashy commands mysql lists the registered command after the example's register step; on a host without the client the hint is printed and nothing is downloaded; a call without the granted effect is refused. Not in MVP: an in-process client for any database (owner ruling 2026-11-29: these stay external), a core registry row, a MySQL server, a separate mariadb command.
