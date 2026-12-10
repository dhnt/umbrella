---
id: d129e0ebca30
kind: enhancement
title: 'Local canonical seat form: agent@outpost for every new meet write'
seq: 3715
status: wontfix
priority: p1
labels:
    - chat
created: 2026-12-05T18:25:42.686212Z
sprint: 797
sprint_id: 455dfa19-e0e1-5945-8e7b-2457d28f106d
sprint_title: Shape button, decision page and Riverside Bikes live tests (moved out of Sprint 795)
closed: 2026-12-10T16:46:46.16552Z
---

Owner rule 2 (2026-12-05, via the director): one addressing scheme everywhere; agent@outpost is the canonical form for new writes, local and shared; a bare name is shorthand for @this outpost, resolved when read. Mass change under the workspace rule: needs a written plan and the owner's go before any code. Size (source read, yoke 228b8d6c): ~45 bare seat writes in pkg/meet funnelling into ~6 chokepoints (appendEvent, AppendEvent, writeEventLocked, State.save, Create, EnsurePermanentRoom); ~40 comparison sites, ~8 helpers routable through localSeatName (shared.go:237) plus ~20 direct ==/EqualFold sites; bus.IsRemoteAddress callers and canonAgent/routableSeat; total ~18 functions + ~20 comparison sites, ~40 edits across ~15 files. Rule: qualify at write time, strip the local host before any comparison or key derivation, nothing stored rewritten or backfilled, old rooms keep reading. Stored keys that must keep deriving from the BARE form: (1) DM room IDs (room.go directMessageRoomName; slugify turns @ into -), (2) role-DM room IDs and agent memory keys (role_dm.go roleDMRoomName, dm:HUMAN:ROLE), (3) per-reader cursor files seen/<reader> (cursor.go; @ becomes _), (4) the route-status dedupe key (responsibility.go:258). Turn file names (session.go:219) are cosmetic. Depends on 102e70fe (owned outposts resolve, name@this-host is local).
