---
id: 87336fb28bb7
kind: bug
title: 'A candidate preview is only reachable at the console''s local address: through the outpost mount it answers 404, so a member away from the owner''s host cannot open a preview'
seq: 4086
status: todo
priority: p2
labels:
    - shaping
    - team-space
created: 2026-12-11T08:28:51.537526Z
sprint: 840
sprint_id: 42ec1208-34cc-56ef-b213-4955c13dc4f0
sprint_title: 'Team shaping across vendors: the typical team (A owner, B and C members, one vendor each) group-shapes one starter app, row by row'
---

Found by the Sprint 837 six-starter run on the gate host, 2026-12-11 (evidence /srv/s837/hse/evidence-001908.log, sub-result preview-through-mount for artisan, club, household, professional, storefront). shape_preview returns url http://127.0.0.1:22749/shape/APP/preview/ID/ (the console's loopback address). Requested there by the owner on the host, the preview serves the candidate's pages and JSON (preview=PASS in all five shape rows). Requested through the outpost front mount (/app/apps/shape/APP/preview/ID/), root and JSON both answer 404 page not found. A member's assistant gets the same loopback URL from shape_preview and cannot use it from another machine. To decide with the owner before any fix: is a member meant to preview a candidate remotely (the member may call shape_preview today), or is preview an on-host step? Under the owner's rule that only data travels and each member renders their own view, the member-side answer may be the candidate's data and diff, not the owner's rendered preview. Either way the tool should not hand a member an address they cannot open: return a reachable address, or say that preview is on the host and name what the member can call instead (shape_show, the diff).
