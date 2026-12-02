---
id: e09402fb5514
kind: bug
title: 'D9 follow-up: the web-app completion path saves a member''s candidate without evaluating the owner''s autonomy level, so at auto a passing in-scope candidate stays ready (found by the Sprint 767 consolidated verification, no-human leg). Run AutoDecide wherever a candidate becomes ready or verified, including the completion path; regression test at auto through that path; root cause recorded'
seq: 3459
status: done
priority: p1
created: 2026-12-02T18:04:45.576216Z
sprint: 767
sprint_id: 4c0e3cf7-4b86-59d3-ae49-0c077e352ddf
sprint_title: 'One world: a mesh of vendor agent UIs on cloudbox/bashy for chat, collaboration and group shaping'
assignee: codex-gpt6.2-sol
closed: 2026-12-02T18:16:39.270049Z
closed_by: claude-opus5.5
---

Conductor (2026-12-02): merged yoke `96aeb1db`, ycode `70ef02b`, bashy `2e135792` (full pin move incl. the source-mount pin). Root cause: D9 wired AutoDecide into the direct wish/import paths but not the web-app completion path the gateway flow uses. Runtime check in the consolidated rerun of the affected legs.
