---
id: c59ddf1f6bff
kind: task
title: bashy todo ignores BASHY_HOME for the host store (writes the real ~/.bashy/todo)
seq: 3956
status: done
created: 2026-12-10T10:09:38.06767Z
assignee: claude-opus5.5-s832
sprint: 832
sprint_id: 4225137f-3c67-57cd-a679-1699688b4076
sprint_title: Fix all known bugs and cut bashy/outpost rc.50 + cloudbox train (no features)
closed: 2026-12-10T18:59:34.400007Z
closed_by: claude-opus5.5-s832
---

Seen 2026-12-10 (Sprint 824 S12): in a non-repo temp dir with BASHY_HOME=<tmp>, bashy todo add wrote ~/.bashy/todo/steward/<id>-seed.md (the real home). Expected: the host store under $BASHY_HOME/todo, like other bashy stores, so tests and sandboxes cannot write the user's list. Check: BASHY_HOME=$(mktemp -d) bashy todo add x --no-sprint in a non-repo dir creates the file under that BASHY_HOME.
