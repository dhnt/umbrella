---
id: 176ec492f8d6
kind: bug
title: website.bsh serve does not start or register the site MCP
seq: 3700
status: done
priority: p1
labels:
    - site
created: 2026-12-05T15:24:31.46781Z
sprint: 795
sprint_id: 5e960a5b-3a65-51be-be6f-12329464a109
sprint_title: Shape button to the director, shown on Riverside Bikes
---

Found in Sprint 794 R2k (2026-12-05): examples/shaping/website website.bsh serve builds the root Go package and registers the app with outpost apps add --port --trust-cloud-identity, but never starts 'bashy mcp serve --site-dir LAYER --site-app APP' or registers --mcp-port; the template proxies /mcp to the original site, and outpost site_mcp.go needs MCPPort explicitly. So a site enabled with website.bsh has no site MCP (no shape_wish, no site_request) unless both are composed by hand. Fix: serve starts the site MCP for the layer and registers its port.

Also found (Sprint 794 R2k, 2026-12-05): `bashy mcp serve --site-dir` expects a
site module with `cmd/server`, while the website layer written by
`website.bsh enable` is a root Go package with no `/llms.txt` or page twins, so
the site MCP's read tools (list_pages, read_page, cite) do not work against a
website-layer site. `site_request` does not use the site renderer, so a
visitor's question still works; the read tools are part of this gap.
