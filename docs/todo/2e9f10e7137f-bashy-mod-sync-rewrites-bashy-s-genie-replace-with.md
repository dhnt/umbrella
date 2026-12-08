---
id: 2e9f10e7137f
kind: bug
title: bashy mod sync rewrites bashy's genie replace without its v0.0.0 left side, breaking TestSiblingPinsAgree
seq: 3842
status: done
priority: p1
created: 2026-12-08T14:14:57.943256Z
closed: 2026-12-08T17:56:23.298847Z
---

Seen twice: restored by 34ac045f (12-06), broken again by the Sprint 804 pin bump 8e1f9d14 (12-07), restored for rc.48 by 3e63ab5e. Expected: the bump keeps 'replace github.com/qiangli/ycode/examples/genie v0.0.0 => ...@<ycode pseudo>' and moves only the right side to the ycode pin's timestamp+revision. Found by the Sprint 813 manager in the rc.48 dag test.

Root cause (product defect): TestSiblingPinsAgree requires the version-qualified Genie replacement. In the same dev-box Go toolchain, bashy mod sync on a temporary copy of current go.mod (controlled module lookup and tidy, real go mod edit) dropped v0.0.0. The recorded bashy transition is 1cd5ace5^ -> 1cd5ace5, and the Sprint 804 recurrence is 8e1f9d14^ -> 8e1f9d14. Yoke introduced the path-only edit key in 018e9688 and retained it when b1780425 corrected right-side version resolution. SiblingRequires discards Replace.Old.Version, so Sync passes a wildcard key to go mod edit. Preserve the matched left-side selector and cover it with TestSyncPreservesVersionedGenieReplace.


Fixed 2026-12-08, yoke 0d33fbaa (root cause: 018e9688 keyed replace edits by path only, dropping the v0.0.0 qualifier). Test TestSyncPreservesVersionedGenieReplace. The cascade script workaround is no longer needed.
