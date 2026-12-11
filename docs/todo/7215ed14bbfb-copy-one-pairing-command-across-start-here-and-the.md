---
id: 7215ed14bbfb
kind: doc
title: 'copy: one pairing command across start-here and the setup doc'
seq: 4042
status: done
priority: p2
labels:
    - copy
created: 2026-12-11T00:04:52.535087Z
assignee: claude-opus5.5-s833
sprint: 833
sprint_id: c2f46f22-0f58-5db9-8225-31c8cc830732
sprint_title: Discovery front door and store listing (after the rc.50 release)
closed: 2026-12-11T00:41:06.309144Z
closed_by: claude-opus5.5-s833
---

Found by the Sprint 833 front-door rerun (Claude Code, rc.50): kb start-here tells an agent to pair with 'outpost register --code <code>', while the setup doc says 'bashy login --server ... --code <code>'. An agent reading both cannot tell which is current. Pick the supported command, state it once, and reference it from the other page.
