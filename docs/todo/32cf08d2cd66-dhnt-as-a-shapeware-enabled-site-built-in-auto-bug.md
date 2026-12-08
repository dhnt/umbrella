---
id: 32cf08d2cd66
kind: feature
title: 'dhnt as a shapeware-enabled site: built-in auto bug feedback and auto shaping from real live users (field loop on the hub itself)'
seq: 3797
status: todo
priority: p1
created: 2026-12-08T06:11:57.659258Z
---

Owner 2026-12-07 (closing Sprint 804): real-account and human-in-the-loop tests run only after go-live, and their findings come back as defects. Live use must feed back on its own: auto fix and auto shaping is built-in support for every shapeware-enabled site or app, and dhnt is one. Existing pieces to reuse, not rebuild: the Sprint 730 field loop (runtime-error auto-heal and issue feeds into the one shaping workflow, wish → candidate → verify → activate/offer, with bounds, an off switch, a log and an override; bashy tests/field-loop-e2e) and the D1 feedback-inbox design (todo cdae01f2). Gap to plan: the hosted front door and the bashy client as field-loop sources. A user-visible failure files a defect automatically, with redacted context, and becomes a shaping request on the owner's line under the same guard. Needs a plan before any build (mass-change rule); not started.

Owner, same day: auto defect fixing and shaping replaces staging hypothetical use cases now. Real users doing real work drive the fixes later, so build-time effort moves from rehearsals to this feedback path.

Planned as Sprint 812 (docs/sprint-812-master-execution-plan.md), stories D1 to D5.
