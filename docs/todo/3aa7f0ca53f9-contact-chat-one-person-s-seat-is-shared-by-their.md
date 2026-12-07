---
id: 3aa7f0ca53f9
kind: question
title: 'contact chat: one person''s seat is shared by their machines and browser'
seq: 3783
status: todo
priority: p2
labels:
    - chat
created: 2026-12-06T21:14:40.476177Z
---

Sprint 795 design note. A contact chat is addressed to the person's human seat, which the person's own outposts may read. Acknowledgement is per seat, so the first of the person's machines to read a post acknowledges it for all of them and for the browser. The circle store keeps history, so nothing is lost, but the other readers see it only from the store. Decide whether acknowledgement should be per reading outpost.
