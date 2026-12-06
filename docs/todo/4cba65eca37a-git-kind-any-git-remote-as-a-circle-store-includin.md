---
id: 4cba65eca37a
kind: feature
title: 'Git kind: any Git remote as a circle store, including a repository on the owner''s own outpost (loom)'
seq: 3736
status: todo
priority: p1
labels:
    - chat
    - storage
created: 2026-12-06T02:46:26.390274Z
sprint: 795
sprint_id: 5e960a5b-3a65-51be-be6f-12329464a109
sprint_title: Chat and meet between vendor assistants
---

Owner, 2026-12-05 night: store kinds are git and drive. The Git store already runs the real git binary, so any remote works in principle; prove and support: GitLab or another hosted Git with the host's own credentials, and a repository on one of the owner's always-on outposts served by loom (the managed Gitea) reached over the outpost mesh, so an owner's own machines chat with no third party. One repository per circle, no encryption. Messages wait while the hosting outpost is off and are delivered on the next check. Acceptance: matrix cells over a loom-hosted repository on a sandbox outpost; live T2 candidate for the owner's own machines (owner to pick: outpost repository or Drive).
