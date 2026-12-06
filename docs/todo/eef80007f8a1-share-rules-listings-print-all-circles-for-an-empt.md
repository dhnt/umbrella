---
id: eef80007f8a1
kind: enhancement
title: 'Share rules: listings print "all circles" for an empty circle list, and the share verbs take an explicit --all-circles flag'
seq: 3776
status: todo
priority: p3
labels:
    - sharing
created: 2026-12-06T19:51:45.514333Z
---

Owner 2026-12-06: a rule that names no circle means all circles; that is the intended wire meaning and no named constant is added. The empty list is also what an app that serves every circle needs, since owners add and remove circles and an exhaustive list cannot be kept (see docs/sprint-803-master-execution-plan.md, Terms). Problem: the meaning is invisible. A listing shows an empty circles list, and a share made with only --group or --email spans every circle without saying so. Behavior, client side only, no wire change: (1) bashy share ls and share who, suite shares, satellite admit listings and outpost apps shares print the words all circles where the rule's circle list is empty, in plain output; JSON keeps the empty array. (2) bashy share add, suite share, satellite admit and outpost apps share accept --all-circles as the explicit spelling of an empty list; it sends the same empty array and is refused together with --circle, with an error that names the fix. A rule with no --circle keeps working as today; whether to require the flag later is a separate owner decision. Code: yoke pkg/fleet share_grant_cmd.go, share_who_cmd.go, suite_cmd.go, outpost cmd/outpost/apps_share.go. Verification: unit tests per verb for the printed words and for the flag producing an empty circles array; the refusal case.
