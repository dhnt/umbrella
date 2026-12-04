---
id: 9b2455a99009
kind: feature
title: 'R1: mb and room prune with date and field filters'
seq: 3615
status: todo
priority: p1
created: 2026-12-04T22:54:56.115108Z
sprint: 793
sprint_id: 7dd26da5-18d7-58ca-b5fe-bcdf301c763e
sprint_title: 'Message retention: keep forever, prune by date and fields'
---

bashy mb prune and bashy room prune on yoke pkg/prune, covering live files and monthly archives. Shared filter vocabulary: --older/--before/--after and --from/--to/--topic|--room/--sprint/--kind, combined with AND; a field a noun does not carry is rejected with the fields it accepts. Preview by default, --apply removes. Unread directed entries are kept unless --include-unread (logged: who, filter). Sequence numbers never reused; a pruned seq resolves as 'pruned on DATE by FILTER'. Acceptance (fixture stores): preview lists exactly the filtered set; --apply removes it and nothing else; an unread directed post survives without the override; findArchivedPost/Event of a pruned seq reports pruned. Sections 3-4 of docs/design-message-retention-prune.md.
