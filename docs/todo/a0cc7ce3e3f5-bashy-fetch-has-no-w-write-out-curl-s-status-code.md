---
id: a0cc7ce3e3f5
kind: wish
title: bashy fetch has no -w/--write-out (curl's status code after the body)
seq: 3927
status: todo
priority: p3
labels:
    - yoke
    - fetch
created: 2026-12-10T01:44:28.595374Z
---

Wish (one sighting, owner rule: agents are the customer). Writing examples/club/club.bsh get() for Sprint 823 B1, an agent reached for curl's -w '\n%{http_code}' to read a refused request's status and body in one call: bashy fetch has no -w. Workaround used: fetch --json and read .status_code and .body from the bashy-fetch-v1 envelope. Expected: -w/--write-out with at least %{http_code}, as curl documents.
