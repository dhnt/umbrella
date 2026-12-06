---
id: bd2c10261c59
kind: bug
title: bashy hint wrongly says 'that command does not support --json' for gh release view --json
seq: 3771
status: todo
priority: p2
labels:
    - hints
reporter: claude-opus5.5
created: 2026-12-06T17:36:29.595369Z
---

2026-12-06: /opt/homebrew/bin/gh release view TAG -R OWNER/REPO --json assets -q ... succeeded and printed the assets, yet bashy emitted hint 'that command does not support --json directly — try bashy adapt --json -- CMD'. gh supports --json on view/list commands. A wrong hint sends agents to a needless workaround. Expected: no hint when the real tool accepts --json (check the tool's own flag set, or only hint after a non-zero exit naming the flag).
