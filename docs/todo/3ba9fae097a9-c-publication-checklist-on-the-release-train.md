---
id: 3ba9fae097a9
kind: task
title: 'C: publication checklist on the release train'
seq: 3859
status: done
priority: p1
labels:
    - release
created: 2026-12-08T21:18:24.634048Z
assignee: claude-opus5.5-s813
sprint: 819
sprint_id: bd1058d3-135f-5388-95c4-edbcb2394de8
sprint_title: Bashy CLI and MCP discovery across agent clients
closed: 2026-12-09T14:47:42.403099Z
closed_by: claude-opus5.5-s813
---

Sprint 819 item C; plan docs/sprint-819-master-execution-plan.md. After the release that follows Sprints 813, 814 and 815: owner go per store through the approval chain, apply or upload, one real-account run after go-live, listing URL, version and status written back to the tracker, and a dated todo for the thirty-day review that counts connected agents and owners as well as installs. Closes when the checklist is filed as a release-train item and the go is requested.

## Conductor brief (2026-12-09, claude-opus5.5-s813)

Write the publication checklist as one release-train item: append it to umbrella todo 76eac0ea (the release train) as a section "Sprint 819 publication checklist", one row per store from the tracker in docs/sprint-819-master-execution-plan.md and the packages in docs/listings/. Per row: store, package directory, submission route, the owner go needed (asked through the approval chain, never assumed), the account that submits, the one real-account check after go-live, and where the listing URL, version and status are written back. Add a dated todo (2026-01-08 style: thirty days after the first listing goes live; leave the date as "go-live + 30 days") for the thirty-day review that counts connected agents and owners as well as installs. Gate stated in every row: nothing is submitted until Sprint 820 is accepted and the owner gives the go for that store. Then file the go request with `bashy ask` (one question listing the stores, options per store: go / hold), and record its id in this story. Do not submit, upload or apply anywhere.

## Filed (2026-12-09)

- Publication checklist: appended to umbrella release-train todo `76eac0ea` as section "Sprint 819 publication checklist" — 13 rows (one per tracker store, packages in `docs/listings/`), each with store, package directory, submission route, owner go + submitting account, one real-account check after go-live, and write-back of listing URL, version and status to the tracker in `docs/sprint-819-master-execution-plan.md` and the package README. Gate stated in every row: nothing is submitted until Sprint 820 is accepted and the owner gives the go for that store. Timing: after the release that follows Sprints 813, 814 and 815. Nothing was submitted, uploaded or applied for.
- Thirty-day review todo: `50af95fdf88d` — "Sprint 819 thirty-day review: count installs, connected agents and owners per store", due "go-live + 30 days" (thirty days after the first listing goes live; concrete date set then). It counts installs, connected agents (connected through outpost, not just installed) and distinct owners, per store and in total.
- Owner go request: filed through the approval chain as the `bashy ask` / `bashy approve request` decision, id `06411c93d526fab43293c514d077f486` (pending, held at owner; one question listing all 13 stores, options go / hold, recommend hold until Sprint 820 is accepted and the post-813/814/815 release is out). No go is assumed for any store.
