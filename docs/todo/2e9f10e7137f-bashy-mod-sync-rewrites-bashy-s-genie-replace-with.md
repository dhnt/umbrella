---
id: 2e9f10e7137f
kind: bug
title: bashy mod sync rewrites bashy's genie replace without its v0.0.0 left side, breaking TestSiblingPinsAgree
seq: 3842
status: todo
priority: p1
created: 2026-12-08T14:14:57.943256Z
---

Seen twice: restored by 34ac045f (12-06), broken again by the Sprint 804 pin bump 8e1f9d14 (12-07), restored for rc.48 by 3e63ab5e. Expected: the bump keeps 'replace github.com/qiangli/ycode/examples/genie v0.0.0 => ...@<ycode pseudo>' and moves only the right side to the ycode pin's timestamp+revision. Found by the Sprint 813 manager in the rc.48 dag test.
