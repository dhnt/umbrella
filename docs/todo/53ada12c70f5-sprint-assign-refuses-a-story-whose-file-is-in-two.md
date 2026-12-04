---
id: 53ada12c70f5
kind: bug
title: sprint assign refuses a story whose file is in two tracked todo stores, and no verb untracks one
seq: 3616
status: todo
priority: p2
labels:
    - sprint
created: 2026-12-04T23:57:55.466034Z
---

Seen on Sprint 789, 2026-12-04. The sprint was created in the shared umbrella checkout; workers run from a plain clone at origin heads, as the stale shared checkout requires. After the first assign from the clone, both checkouts' docs/todo are stores the sprint tracks. A later 'bashy sprint assign 789 STORY --repo CLONE' for a story present in both fails: 'claim worker story: explicit story <id> resolves to 2 stores; require an unambiguous sprint/story link', and leaves status: assigned and a weave number in the story's frontmatter. Stories filed only in the clone assign fine. The sprint card also counts each story twice (5/16 shown for a 9-story sprint). 'bashy sprint track' adds a store; nothing removes one, and --repo does not disambiguate. Workaround used: file a second story in the clone only that carries the same work (C2c for C2). Wanted: --repo decides which store is meant, or an untrack verb; the error names the fix; a refused assign leaves the story file unchanged; the card counts a story id once. Venue: not environment; same on any host with two checkouts of the store. Class: product defect, not yet bisected.
