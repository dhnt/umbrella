---
id: 727ef356ff3e
kind: task
title: 'approve: an agent''s approval for a person does not record which delegation it matched'
seq: 3675
status: todo
priority: p3
created: 2026-12-05T10:04:53.184398Z
---

Found by Sprint 794's starter gate (2026-12-05). An approval genie gives for the owner is recorded as by=<agent>, via=delegate, on_behalf_of=<person>, but neither the decision, the stored decision nor the 'approve allow' output retains the delegation it matched (the person who gave it, the agent named, kinds, sprints). A reader cannot tell from the record which grant authorised the decision; the gate states this gap in its evidence instead of reconstructing it. Want: the decision carries the matched delegation's identity. Approval package (Sprint 791's area); not changed in Sprint 794.
