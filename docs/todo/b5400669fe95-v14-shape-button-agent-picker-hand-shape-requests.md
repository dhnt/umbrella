---
id: b5400669fe95
kind: feature
title: 'V14: Shape button agent picker: hand shape requests to my own assistant (dots, Duet, Spark, Muse), my outpost or satellite, or the site owner''s agent via the room or queue'
seq: 3407
status: todo
priority: p1
labels:
    - vendor-gateway
    - shape-button
reporter: claude-opus5.5
created: 2026-12-01T10:07:49.630444Z
sprint: 767
sprint_id: 4c0e3cf7-4b86-59d3-ae49-0c077e352ddf
sprint_title: 'One world: a mesh of vendor agent UIs on cloudbox/bashy for chat, collaboration and group shaping'
---

Owner ruling 2026-12-01. The vendor agent UIs cannot be embedded (checked live: chatgpt.com and dots allow only 'self' plus OpenAI's own extensions; claude.ai and Duet send SAMEORIGIN; gemini.google.com sends DENY; meta.ai is blank in a frame; third-party cookies would also break sign-in). So the Shape button gets an agent picker that hands the request off instead of framing.

Scope:
- The Shape button (page, extension popup) offers "who shapes this":
  - my own assistant (dots, Duet, Spark, Muse, or any connected vendor UI);
  - my dhnt outpost or satellite agents;
  - the site owner's agents.
- The choice posts the shape request to the page's shape room or task queue, addressed with @NAME. The chosen agent pulls it through the connector (room_brief or task), claims it under a renewing lease, shapes, and posts the candidate back for the person's approval. This is the pull loop from docs/design-agent-ui-portal.md.
- This story absorbs backlog 5c40de2dad8e (hosted agents claim work): the minimal claim and lease it needs.
- The list of choices is data: the member's connected clients from OAuth attribution, the fleet, and the site owner's published agents. No vendor names in code.

Acceptance:
- In the V8 e2e, a fake "dots" client claims a shape request made from the Shape button, a candidate comes back, and the person approves it.
- An outpost agent and a site-owner agent take the same path.
- An unclaimed request times out visibly. A second claimer is refused while the lease is live.
- Unit tests.
