---
id: b91233b6f124
kind: enhancement
title: 'H1: The Shape button hands the wish to the shaping seat''s director'
seq: 3651
status: wontfix
priority: p1
labels:
    - shaping
    - director
created: 2026-12-05T05:33:31.86285Z
sprint: 797
sprint_id: 455dfa19-e0e1-5945-8e7b-2457d28f106d
sprint_title: Shape button, decision page and Riverside Bikes live tests (moved out of Sprint 795)
closed: 2026-12-10T16:46:43.137298Z
---

Owner idea, 2026-12-04, during Sprints 791 and 794: link the Shape button to the outpost, a localhost connection to the steward or genie, or through the satellite, depending on configuration and where the dev machine is.

What exists (read from source the same evening). The Shape panel on a shaped site (bashy examples/shaping/website, template/public/shaping.js) already calls the app's own site MCP on the same origin, tool shape_wish, identified by the visitor's signed-in session. The site MCP (bashy internal/agentos/mcp_site.go) runs the shape verb on the host that serves the app: a member with shape scope gets a candidate, anyone else files a request on the owner's queue. So the button already reaches the outpost, directly on localhost when the page is served from this host and through the satellite when it is served publicly. Nothing on the hub is involved in the decision.

What is missing. The wish is not handed to anyone who starts work. The host that serves the page builds the candidate itself with whatever agent it has, or the request waits in the owner's queue. Sprint 794 story R6 adds the director: a seat's steward that takes a circle member's request from the inbox, starts the seat's harness, and sits in the chain of command with a start cap, a time limit, an explicit identity and a delegation. The Shape button does not use it.

Wanted, as the smallest change: shape_wish posts the request into the app's shaping room as the signed-in member, addressed to the seat that shapes (the contractor's, or the owner's own when there is no contractor), and the director there does the rest. Where that seat is comes from configuration: on this host the post is a local write; on another host it travels by the circle's storage, as Sprint 789 built. The existing queue and scope rules stay: who may ask, who may shape, and only the owner approves. A visitor with no account still gets only the personal wishes that need no model.

Why it matters. It makes the Shape button the front end of the chain of command, so a person with only a browser (the admin in the A/O/C case) starts real work without an agent of their own, and every guard the director has applies to requests from the page.

Not before Sprint 794's director has landed and its gate is green. Then one story plus one gate case: a signed-in member presses Shape on the reference app, the director starts the stand-in harness, the owner approves, the page changes. Repositories: bashy, yoke. No hub change expected; if one is found, stop and report.

## As story H1 of Sprint 795, 2026-12-04

Read docs/sprint-795-master-execution-plan.md first. Build: shape_wish posts the request into the app's shaping room as the signed-in member, addressed to the seat that shapes (the contractor's, or the owner's own when there is no contractor); the director there starts the harness. The seat is set with one verb, also offered as an MCP tool with the same name and arguments. On this host the post is a local write; on another host it travels by the circle's storage. Unchanged: a member without the shape scope lands on the owner's queue; a visitor with no account reaches no model; only the owner approves. Every director guard applies; the request text is data. Acceptance: unit tests for a member's wish reaching the director and starting the harness, the queue case, the anonymous case, an unconfigured seat failing with the cause and the fix, and the verb matching its MCP tool; existing shaping tests unchanged; Windows native as well as macOS and Linux. Depends on H0.
