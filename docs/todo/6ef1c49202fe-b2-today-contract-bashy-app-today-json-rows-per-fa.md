---
id: 6ef1c49202fe
kind: feature
title: 'B2 Today contract: bashy APP today --json rows per facet'
seq: 3924
status: done
priority: p1
labels:
    - today
    - apps
created: 2026-12-10T00:24:50.814923Z
assignee: claude-opus5.5
sprint: 823
sprint_id: ab406181-0776-5990-911a-b83fae224c1e
sprint_title: Apps as facets of one app per person (facet blueprint, app data, Today contract)
closed: 2026-12-10T02:46:54.80024Z
closed_by: claude-opus5.5
---

Plan story B2 (gap G5). Depends on B1. Each app's command offers 'today --json' returning rows {id,title,count,next} for the caller's facet, none for a dormant facet; bashy/examples/today/runner/engine.bsh calls it for every installed app that has the verb. Acceptance: Today contract test with two apps and three facets, one dormant; existing Today tests stay green.
