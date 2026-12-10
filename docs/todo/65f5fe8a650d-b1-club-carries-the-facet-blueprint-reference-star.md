---
id: 65f5fe8a650d
kind: feature
title: B1 club carries the facet blueprint (reference starter)
seq: 3923
status: done
priority: p1
labels:
    - apps
    - shaping
    - starters
created: 2026-12-10T00:24:50.278644Z
assignee: claude-opus5.5
sprint: 823
sprint_id: ab406181-0776-5990-911a-b83fae224c1e
sprint_title: Apps as facets of one app per person (facet blueprint, app data, Today contract)
closed: 2026-12-10T02:10:07.868025Z
closed_by: claude-opus5.5
---

Plan story B1 (gaps G2, G3, G6). Depends on Y1. In bashy/examples/club: facets declared in shaped.json (visitor and owner active; member groups such as admin dormant; curated visitor options per owner decision D2: options the owner offers, chosen and stored by the visitor, no model call); route by the console relationship (CLUB_PASSCODE only for the standalone run); one per-facet access check; a dormant facet answers as the nearest active facet and names the wish that activates it; club.bsh reaches the console-hosted app by default, --url for standalone. Acceptance: tests per active facet and for the dormant answer; a test activates the admin facet with a wish-sized change (a view plus an access rule) and nothing else; CLI test through every verb against the console with fake principals.
