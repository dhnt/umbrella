---
id: 176ec492f8d6
kind: bug
title: website.bsh serve does not start or register the site MCP
seq: 3700
status: todo
priority: p1
labels:
    - site
created: 2026-12-05T15:24:31.46781Z
---

Found in Sprint 794 R2k (2026-12-05): examples/shaping/website website.bsh serve builds the root Go package and registers the app with outpost apps add --port --trust-cloud-identity, but never starts 'bashy mcp serve --site-dir LAYER --site-app APP' or registers --mcp-port; the template proxies /mcp to the original site, and outpost site_mcp.go needs MCPPort explicitly. So a site enabled with website.bsh has no site MCP (no shape_wish, no site_request) unless both are composed by hand. Fix: serve starts the site MCP for the layer and registers its port.
