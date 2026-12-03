---
id: b304074d514e
kind: task
title: 'Sharing: an owner cannot find what shares a host. A member sees ''shared by OWNER'' rows for the owner''s hosts (from /api/shared/hosts: host shares AND suite entries), but the host''s Sharing panel lists only direct host shares (ListByOwnerHost does not expand suite grants), so the owner finds nothing to revoke. Fix: the host Sharing panel lists every grant that reaches the host, each labeled with its source (''direct'', ''via suite NAME'', ''circle NAME'') and a revoke/edit link to where it lives; the recipient''s row says how it was shared (''via suite NAME'');  and the gateway say the same; plus the kb page for unsharing. Seen 2026-12-02 (owner: two of the owner''s hosts listed as shared to a member account, nothing on the host pages).'
seq: 3446
status: wontfix
priority: p1
created: 2026-12-02T08:39:08.300001Z
sprint: 778
sprint_id: 3c04791c-d277-548f-b96d-58978ee07db5
sprint_title: 'Critical carry-over from 770/771: share apps (A/O/C), outpost install/upgrade for the always-on steward, module-proxy integrity'
closed: 2026-12-03T07:00:26.741601Z
---

## Closed as duplicate (sprint 778 manager, 2026-12-02)

Folded into 88bfcf61 item 4 (share sources: every share row shows direct / via suite / via circle and links to where it is revoked). Tracked there; nothing separate to deliver.
