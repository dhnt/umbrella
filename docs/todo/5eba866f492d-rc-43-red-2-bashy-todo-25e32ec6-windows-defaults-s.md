---
id: 5eba866f492d
kind: task
title: 'rc.43 red 2 (bashy todo 25e32ec6): Windows defaults stop at replicate-media because examples/defaults/bashy-defaults.bsh (~line 251) passes the shell''s POSIX-style /c/... path to the child bashy.exe tool add, which opens it as a native Windows path. Fix at the cause: convert to a native path for the child (reuse the native_path helper idea from examples/media/media.bsh), keep the adapterembed copy in sync, add a test, verify on the Windows QA lane. Branch fix-25e32ec6-defaults-winpath off bashy main.'
seq: 3437
status: done
priority: p1
created: 2026-12-01T21:43:00.46226Z
assignee: codex-gpt6.2-sol
sprint: 771
sprint_id: d8f51a0f-509c-53d3-8aa1-e6be98a8a528
sprint_title: 'Vendor ranking and integration plan: identify, rank and integrate assistants and services (catalog-driven)'
closed: 2026-12-02T01:47:55.965235Z
closed_by: claude-opus5.5
---
