---
id: dd130156c875
kind: spike
title: 'S7 design: shared context/memory for named bashy agents under ~/.bashy'
seq: 3479
status: done
priority: p1
labels:
    - memory
    - design
created: 2026-12-03T01:19:24.299898Z
assignee: claude-opus5.5
sprint: 776
sprint_id: 60873d69-7da5-5da8-ae0a-2b28ec9a5fe5
sprint_title: 'Always-on steward: switchable agent, one chat door, shared agent memory'
closed: 2026-12-03T02:20:56.671976Z
closed_by: claude-opus5.5
---

Design (conductor) a general shared context/memory keyed by named agent or role (steward, conductor:N, dm-<human>-<role>) under ~/.bashy/, so any conversation survives switching the backing tool/vendor. Reuse existing stores (memex/remember, steward journal + handoff notes, chat/meet transcripts); define layout, what is injected at launch, write path, privacy per human, size bounds. Output: docs/design-agent-shared-memory.md + bounded implementation stories. Spec: docs/plan-always-on-steward.md (umbrella).

Use cases to cover (operator 2026-12-02): (1) steward private chat survives a backing-agent switch; (2) sprint manager handover: the sprint manager role (e.g. manager:776) keeps its context in the role memory, so transferring a sprint to a new manager is a read of that memory instead of a re-brief. Reuse the existing sprint card continuity record and lease; do not duplicate it.
