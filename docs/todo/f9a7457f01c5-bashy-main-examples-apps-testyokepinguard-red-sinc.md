---
id: f9a7457f01c5
kind: bug
title: 'bashy main: examples/apps TestYokePinGuard red since d5147508 (custom/go.mod yoke pins trail root go.mod)'
seq: 3911
status: done
priority: p1
labels:
    - release
created: 2026-12-09T21:20:39.106936Z
closed: 2026-12-09T21:32:20.130988Z
---

Found 2026-12-09 while verifying the artisan/storefront merge. Failing: examples/apps TestYokePinGuard: '../../custom/go.mod pins github.com/qiangli/yoke v0.0.0-20261209094937-98923a68a3ec, root pins v0.0.0-20261209180800-596febf2f1f4'. Cause (classified: product/repo defect, a pin cascade missed one consumer): d5147508 (gateway run_tool runs bashy verbs) moved the root go.mod yoke pin; custom/go.mod still pins the rc.49 cascade a6f60623. Fix where it lives: bump custom/go.mod's yoke modules to the root pin (the pin owner, claude-56cccfc8, was asked over mb). Rerun: GOWORK=off go test -run TestYokePinGuard ./examples/apps/ in bashy.
