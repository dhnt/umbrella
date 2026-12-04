---
id: 56e62652d405
kind: test
title: board test reads the host's real personal todo root
seq: 3612
status: todo
priority: p2
labels:
    - board
created: 2026-12-04T22:28:20.068007Z
---

TestTodoSourceUsesRegisteredSprintStoresInsteadOfCheckoutSnapshots (yoke
pkg/board, case registered-store-unreadable=false) fails on any host with
personal todo lists for more than one owner: todoStores reads the real
todo.Root() and reports "2 of 6 store(s) not read: user claude-sonnet5.5;
user s690-codex-manager". Fails at origin/main too (checked 2026-12-04 on
the dev box), so it is a test defect (missing isolation of the todo root),
not a product regression. Fix: point the todo root at a temp dir in the test.
Found while fixing todo 616fe3f2.
