---
id: b29c4480ee5d
kind: bug
title: Site MCP read tools (list_pages, read_page, cite) do not work against a website-layer site
seq: 3717
status: todo
priority: p2
labels:
    - site
created: 2026-12-05T18:31:34.133519Z
sprint: 795
sprint_id: 5e960a5b-3a65-51be-be6f-12329464a109
sprint_title: Shape button to the director, shown on Riverside Bikes
---

Split from 176ec492 (2026-12-05; startup and port registration landed in bashy c6bd7ccd/890f41f3). bashy mcp serve --site-dir expects a site module with cmd/server; the website layer written by website.bsh enable is a root Go package without a public page catalog, /llms.txt, or Markdown and JSON page twins with stable revisions and section IDs. Worker's read (run 255): for an upstream that already publishes the site read contract, use the registered outpost upstream; a plain website needs that content contract generated. site_request and shape_wish do not depend on it.
