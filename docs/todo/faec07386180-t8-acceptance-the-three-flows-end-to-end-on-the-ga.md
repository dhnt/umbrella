---
id: faec07386180
kind: test
title: 'T8 acceptance: the three flows end to end on the gate host with fake accounts'
seq: 3841
status: todo
priority: p0
labels:
    - agentic-ux
created: 2026-12-08T14:14:44.469668Z
sprint: 814
sprint_id: 4cd813d7-aec9-5347-9241-20ab6163f353
sprint_title: 'today: the agentic-era starter apps (today, chat, shopping, tasks), shapeable by a person and a team'
---

Depends on T1 to T7. Run, with fake accounts and no person: today for one person and one team; chat by intent with a brief and an on-behalf answer; a storefront order with one budget approval that shows on today. Reuse existing runners; record one evidence record for the candidate. Also assert the two rules: no app data on the hosted plane, and no dependency outside the stack that is not a registered bashy tool. Real-account checks are after go-live, not acceptance.
