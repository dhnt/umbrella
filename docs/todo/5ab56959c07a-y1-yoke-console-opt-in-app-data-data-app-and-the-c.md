---
id: 5ab56959c07a
kind: feature
title: 'Y1 yoke console: opt-in app data ("data": "app") and the caller''s relationship on every proxied request'
seq: 3922
status: done
priority: p1
labels:
    - yoke
    - shaping
    - console
created: 2026-12-10T00:24:49.748869Z
assignee: claude-opus5.5
sprint: 823
sprint_id: ab406181-0776-5990-911a-b83fae224c1e
sprint_title: Apps as facets of one app per person (facet blueprint, app data, Today contract)
closed: 2026-12-10T01:11:14.526035Z
closed_by: claude-opus5.5
---

Plan docs/plan-one-app-every-facet.md story Y1 (gaps G1, G2). shaped.json "data": "app" gives every principal's server process the app's one data dir (writers serialized); each proxied request carries X-Bashy-Relationship, X-Bashy-Principal, X-Bashy-Groups set only by the console and stripped from inbound requests; default unchanged. Code: yoke/pkg/shape/appserver/manifest.go (Server, Parse), yoke/pkg/webconsole/shaped.go (handler, dataDir, store), shaped_server.go (process key, EnvSet). Acceptance: console tests show a visitor POST reaching the owner's process; a per-person app still isolates data; spoofed inbound headers removed; each tier (owner, member with groups, account, visitor, anonymous) arrives as stamped. Then pin yoke into bashy.
