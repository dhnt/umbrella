---
id: 5931e34b17cd
kind: task
title: M1 Release cloudbox with the token scopes widening and the bearer edit endpoint
seq: 547
status: done
priority: p0
labels:
    - tokens
    - release
created: 2026-11-19T20:45:29.420932Z
assignee: claude-opus5.5-s673
sprint: 673
sprint_id: 805fd7b6-ff67-5e09-a28c-f28ee49c74d3
sprint_title: Owner minter bootstrap and session token re-mint
closed: 2026-11-20T16:02:44.559592Z
closed_by: claude-opus5.5-s673
---

Candidate: a cloudbox dev candidate = the current hosted release + bearer PUT /api/v1/tokens/:id, a schema change that widens the stored token scopes, and an embedded UI fix (token dialog reports a failed save), plus docs and an e2e-script fix. Needs the operator's go-ahead. Gates on the Linux test host before release: the hosted release gates (release e2e and the scope-widening migration test). Follow the internal release playbook; the hosted migration widens the stored scopes. Accept: version live, the schema change applied, PUT /api/v1/tokens/:id answers.
