---
id: a98981a3825d
kind: feature
title: bashy feedback request has no --json; agents parse its plain fb- id
seq: 3959
status: todo
priority: p2
labels:
    - feedback
    - agent-wish
created: 2026-12-10T10:38:22.820071Z
---

Agent wish, seen in Sprint 825 L4 (bashy weave #109, codex): the triage skill-script files through `bashy feedback request` and asked for `--json` to get the filed id and count; the command refuses the flag, so the script parses the plain `fb-` id from text. Every other filing verb (todo add) offers --json.

Expected: `bashy feedback request ... --json` prints {"id","created","reopened","count"} (issue.Filed), with the usual envelope. One sighting; nothing built until it recurs (CLAUDE.md, agents are the customer).
