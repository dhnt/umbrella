---
id: 991d257c4a36
kind: bug
title: starter-gate answering-on rows red on rc.50 and rc.51 (harness_question_answering_on times out; answering-no-delegation missing refusal/forwarding evidence)
seq: 4059
status: todo
priority: p2
labels:
    - starter-gate
created: 2026-12-11T06:22:02.452222Z
---

Found by the Sprint 832 S7 classification (story b0e7c781, table in umbrella 453488742). Both opt-in answering-on rows fail on rc.50 and on the rc.51 candidate be342b93; the lane's landing verdict is PASS, the overall verdict FAIL only for these opt-in rows. Not an rc.51 regression. Root cause first: harness_question_answering_on times out; answering-no-delegation reports 'missing refusal and forwarding evidence'. Evidence on the gate host under /srv/s832-*/ logs.
