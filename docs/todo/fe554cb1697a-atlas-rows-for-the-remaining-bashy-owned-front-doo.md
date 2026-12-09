---
id: fe554cb1697a
kind: task
title: Atlas rows for the remaining bashy-owned front-door verbs, so vendor assistants reach them through run_tool
seq: 3912
status: todo
priority: p2
labels:
    - atlas
    - gateway
    - mcp
created: 2026-12-09T21:30:49.079542Z
---

Found by Sprint 822 S5 (2026-12-09): 77 front-door verbs with a synopsis have no atlas row, so run_tool (gateway) refuses them as unknown. S5 added approve, profile and paired-host. Remaining bashy-owned verbs an assistant may reasonably call: contacts, member, feedback, group, offer, desktop, activity, files, instance, journey, limit, memory, outpost, release, remote, resource, satellite, service, suite, token, foreman, fleet (several have typed MCP tools already; check each). Verbs that wrap external programs (aws, az, gcloud, psql, stripe, slack, twilio, ...) stay unknown on the gateway by owner decision (no PATH). Each row needs effects, reversibility, stability and read-only subcommands where reads exist.
