---
id: 9e31b467711d
kind: feature
title: Online drive folder as a second hub storage choice for rooms
seq: 3613
status: todo
priority: p2
labels:
    - comms
created: 2026-12-04T22:44:53.668723Z
---

Follow-up to Sprint 789 (owner decision 2026-12-04): a conversation across outposts or owners keeps its messages in hub storage the parties own. Sprint 789 delivers a Git repository as the first choice. Add a folder on the circle owner's online drive as a second listable choice per circle: same room directory, one file per message named by message id, push and pull from each host. Acceptance: the Sprint 789 end-to-end delivery case passes with a fake drive folder as the storage; storage choices are listed, none hardwired. See docs/sprint-789-master-execution-plan.md.

Owner, 2026-12-05 (evening): for chat between the owner's own machines the owner prefers a Drive folder or S3-compatible storage over a GitHub repository, and deferred setting a GitHub owner store. The first same-owner live test therefore waits on one of these two stores. Recorded only; not started.
