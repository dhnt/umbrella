---
id: 12ca60b6be5a
kind: enhancement
title: 'Release deploy preflight: refuse a hosted deploy when a required secret or setting is missing from the target app'
seq: 4101
status: done
priority: p2
labels:
    - release
created: 2026-12-11T18:14:07.852457Z
assignee: claude-fable5.2
sprint: 838
sprint_id: 6b83289e-71d4-55cc-bc5d-b6ac241ab697
sprint_title: 'Tag/release change rc.52: Go 1.27.5 and patched dependencies, rc.51 advisory waivers removed, deploy preflight for required settings'
closed: 2026-12-12T04:41:19.904939Z
closed_by: claude-opus5.5-s838
---

Observed 2026-12-06 and 2026-12-10: hosted app-platform deploys failed at container start because rotated credentials and a newly required secret were not yet set on the app when the new spec deployed. The platform's automated rollback also failed, since it restarted against the same settings. A later deploy with the settings in place went green (no product defect; ordering/venue cause). Ask: the release/deploy step checks that every secret and setting the candidate requires is present on the target before it triggers the deploy, and fails loudly naming the missing key and the command that sets it. Acceptance: a deploy with a missing required key is refused before the platform deploy starts; a complete one proceeds unchanged.
