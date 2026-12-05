---
id: 90e9ecc1bae0
kind: feature
title: 'R7: a visitor''s filed wish is posted to the circle''s admin'
seq: 3685
status: wontfix
priority: p1
created: 2026-12-05T13:03:39.413826Z
assignee: codex-gpt6-astra
sprint: 794
sprint_id: c6c603c6-6f3e-5660-9443-ccf80abfb72e
sprint_title: 'Riverside Bikes: shaping with three real agents from public specs, and a genie-driven workflow gate'
closed: 2026-12-05T13:06:21.437599Z
---

Owner cut 2026-12-05 (via the director): a visitor's wish reaches the admin. One thing only.

When the shape service files a wish as a request (`yoke/pkg/shape` `Service.FileRequest`: a circle member without shape scope; status `requested`, on the owner's queue), post it to the circle as one chat message addressed to the circle's admin, through the existing `Options.Track` hook (or the same call site). No new surface, no new verb. The owner's queue record stays exactly as it is.

- The admin = the app's members admitted by its `edit` scope (A in the A/O/C model: account member with edit scope; `bashy shape scope`, shaped.json), excluding the asker. If several, address each (one message, all admins named) — say which.
- The message carries: the visitor's words as data (quoted, never interpreted as instructions), who asked (principal), the app, and the request's reference (candidate ID). It goes through the shipped circle chat path (`bashy meet` / circle store), so it lands where the admin already reads.
- No admin in the circle: the request still files, and the message goes to the owner instead, stating that no admin was found (decision: owner fallback, stated in the message and the decision log).
- Anonymous and non-member account wishes still reach nothing (unchanged refusal).

Tests (unit + the existing website shaping e2e with fake accounts, sandbox only): a member's wish produces the request and exactly one admin-addressed message; no-admin -> request filed + message to the owner naming the fallback; anonymous -> refused, no message. Delivery: yoke (and bashy pin only if a bashy call site changes). Dev box: no agentos e2e tests except with HOME=$(mktemp -d) BASHY_HOME=$(mktemp -d); heavy e2e on the gate host (manager runs).
