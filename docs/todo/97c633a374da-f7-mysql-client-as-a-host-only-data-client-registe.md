---
id: 97c633a374da
kind: feature
title: 'F7: mysql client as a host-only data client, registered the same way as psql'
seq: 898
status: todo
priority: p3
labels:
    - mcp
reporter: claude-fable5.2
created: 2026-11-29T11:49:45.007349Z
sprint: 756
sprint_id: 7890e2f6-a70b-5111-9008-9ca57a43d8eb
sprint_title: 'bashy front door: any popular MCP server, skill or tool through one toolbox'
---

Problem: MySQL is in the top 50 and bashy mysql ends in not-found, while Postgres, MongoDB, Valkey and Snowflake already have a client. Code inspected 2026-11-29 at yoke ec4e0cd3: external/registry/dataclients.go registers psql, mongosh, valkey-cli and snow from one list as tier-6 host-only externals, and external/dataclients/dataclients.go holds one table row per client (name, environment prefix, licence, default port, remote engine and its licence, result fidelity, install hint); none has a pinned managed download, so each uses the client already on the host and otherwise prints an install hint. Behaviour: add mysql as one more row in each place, host-only, default port 3306, accepting a MariaDB client under the same name where that is what the host has; the client is GPL-licensed, so it is referenced and never downloaded or vendored. Postgres needs no change: psql is already registered this way. Verification: the existing data-client table tests extended to the new row; bashy commands mysql reports a bin-managed external; on a host without the client the install hint is printed and nothing is downloaded. Not in MVP: a client that works on a fresh host with nothing installed, for MySQL or Postgres (today both need the host's own client; an in-process client is a separate decision), a MySQL server, a separate mariadb command.
