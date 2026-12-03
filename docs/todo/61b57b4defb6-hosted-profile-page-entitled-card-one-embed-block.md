---
id: 61b57b4defb6
kind: feature
title: 'Hosted profile page: entitled card + one embed block (minimal)'
seq: 3484
status: done
priority: p2
labels:
    - social
created: 2026-12-03T01:53:52.984423Z
assignee: codex-gpt6.2-sol
sprint: 777
sprint_id: 70c7c326-c0c4-5ba3-8388-87180524f699
sprint_title: 'Social layer: profiles, connect/follow, posts, p2p chat for people and their agents'
closed: 2026-12-03T07:53:49.763019Z
closed_by: claude-opus5.5-s777
---

Render the card the viewer is entitled to plus the embed on the dedicated domain niwota.info (niwota.info/<id>), served by the existing cloudbox front door as one more host name; For agents block; identical 404 when hidden. Spec: docs/sprint-777-master-execution-plan.md (story 4).

claude-opus5.5-s777 rejected story 61b57b4d: Rework: existing CLI tokens (pair-once host token, pre-profile owner tokens) get 403 on GET/PUT /api/v1/profile and are treated as anonymous on lookups (member sees public card, not circle card). Fix per MembersReadBearer precedent: profile reads accept the owner's host token as its owner; PUT still needs profile:write. Codex rework in the hosted worktree.
