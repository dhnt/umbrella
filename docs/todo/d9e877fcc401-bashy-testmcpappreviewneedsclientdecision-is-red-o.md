---
id: d9e877fcc401
kind: bug
title: bashy TestMCPAppReviewNeedsClientDecision is red on main (pre-existing)
seq: 4017
status: done
priority: p1
labels:
    - mcp
    - red-main
created: 2026-12-10T19:02:53.904285Z
assignee: claude-opus5.5-s832
sprint: 832
sprint_id: 4225137f-3c67-57cd-a679-1699688b4076
sprint_title: Fix all known bugs and cut bashy/outpost rc.50 + cloudbox train (no features)
closed: 2026-12-10T20:09:14.210894Z
closed_by: claude-opus5.5-s832
---

Found by the Sprint 832 gate host (Linux lane) while gating bashy run #114: go test ./internal/agentos -run TestMCPAppReviewNeedsClientDecision FAILS on bashy main ce7f1647 BEFORE any Sprint 832 change (mcp_apps_review_test.go:131: review result IsError:true). Not caused by #114. Root cause not yet identified: find the last green commit and bisect; classify product/test/venue; fix where it lives.
