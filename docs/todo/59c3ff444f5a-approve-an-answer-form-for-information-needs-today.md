---
id: 59c3ff444f5a
kind: task
title: 'approve: an answer form for information needs (today an answer is recorded as an allow with the answer as reason)'
seq: 3647
status: todo
priority: p2
created: 2026-12-05T05:10:33.171992Z
---

Found in Sprint 794 (R6d/R6e review, 2026-12-04). yoke pkg/ask Decision records only Verdict allow|deny (validated in approval.go); there is no answer field. So every link that answers an information need (NeedInfo) records it as an allow with the answer in Reason. An allow on an information need grants nothing (no command, no token), so this is a convention, not a hole, but the record says 'approved' where it means 'answered', and readers and audits cannot tell the two apart.
Want: an explicit answer form, e.g. Decision.Answer, or a third verdict 'answer' valid only for NeedInfo, shown as answered (not approved) by approve show and the chain views.
Until then Sprint 794's seat director uses the existing convention: it records answers to information needs as allow with the answer as the reason, under its explicit agent identity, on behalf of the owner.
Owner of the code: Sprint 791's area (approval package).
