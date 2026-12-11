---
id: 87336fb28bb7
kind: bug
title: 'A candidate preview is only reachable at the console''s local address: through the outpost mount it answers 404, so a member away from the owner''s host cannot open a preview'
seq: 4086
status: done
priority: p2
labels:
    - shaping
    - team-space
created: 2026-12-11T08:28:51.537526Z
assignee: claude-opus5.5-s840
sprint: 840
sprint_id: 42ec1208-34cc-56ef-b213-4955c13dc4f0
sprint_title: 'Team shaping across vendors: the typical team (A owner, B and C members, one vendor each) group-shapes one starter app, row by row'
closed: 2026-12-11T20:46:41.792385Z
closed_by: claude-opus5.5-s840
---

Found by the Sprint 837 six-starter run on the gate host, 2026-12-11 (evidence /srv/s837/hse/evidence-001908.log, sub-result preview-through-mount for artisan, club, household, professional, storefront). shape_preview returns url http://127.0.0.1:22749/shape/APP/preview/ID/ (the console's loopback address). Requested there by the owner on the host, the preview serves the candidate's pages and JSON (preview=PASS in all five shape rows). Requested through the outpost front mount (/app/apps/shape/APP/preview/ID/), root and JSON both answer 404 page not found. A member's assistant gets the same loopback URL from shape_preview and cannot use it from another machine. To decide with the owner before any fix: is a member meant to preview a candidate remotely (the member may call shape_preview today), or is preview an on-host step? Under the owner's rule that only data travels and each member renders their own view, the member-side answer may be the candidate's data and diff, not the owner's rendered preview. Either way the tool should not hand a member an address they cannot open: return a reachable address, or say that preview is on the host and name what the member can call instead (shape_show, the diff).

## Owner direction, 2026-12-11

The question is whose copy of the app. Two separate things, not alternatives:

1. The owner's app, on the owner's outpost (most use cases). A member who proposes a change to it needs a remote preview of the owner's candidate. So this story is to implement the remote preview: an address a member can open through the owner's outpost, with the member's access checked there. The hub stays a coordination and directory service and hosts none of it.
2. A member's own view of the owner's app. Each member shapes their own version. That design is open and is explored with the shapeware epic (story 790c0f68 row 8 records what ships today); it is not part of this story.

## Closed, Sprint 840 (2026-12-11)

Evidence (one record, frozen candidate): gate host /srv/s840/cand10, fakes only; bashy 7830c0ca, yoke 973e5fbd, ycode 69dd1aaf, outpost 65c2d9d1 (all on origin main). Runner rc=0 'PASS hosted starters across vendors' (1070 s); six-starter table ROW PASS=29, NOT_APPLICABLE=2, other=0; unit lanes green on the same candidate (gateway incl. phone-guest tests, autonomy and preview, club incl. CLI against the candidate binary); yoke pkg/shape/..., pkg/fleet, pkg/webconsole green at 973e5fbd; outpost internal/agent grant and site MCP tests green at 65c2d9d1.
Root cause (yoke c7d72d96): the preview route existed only at the console root, so a request through the app's own published route reached the app and got 404. Fix: previews are served under each shaped app's mount at /APP/.shape/preview/ID/ (reserved segment), access checked on the owner's outpost signature: owner and members with edit scope or above; others refused with cause and fix. bashy 84880c2e/1d9e08d0: shape_preview through the outpost returns the app-route address (public base from forwarded headers, else the app-relative path with a note); an app not published through the outpost returns the candidate with a note and no url; on-host CLI keeps the console URL. Six starters: preview-through-mount PASS (member opens pages and JSON through the mount; outsider refused with cause and fix).
