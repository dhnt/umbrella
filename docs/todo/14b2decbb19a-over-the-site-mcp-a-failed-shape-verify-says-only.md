---
id: 14b2decbb19a
kind: bug
title: Over the site MCP a failed shape_verify says only 'verification failed', and shape_show returns an empty result to the owner
seq: 4087
status: todo
priority: p2
labels:
    - shaping
    - errors
created: 2026-12-11T11:10:15.963392Z
---

Found in Sprint 837 (six-starter run, today/shape, before its contract was fixed; evidence /srv/s837/hse/evidence-001908.log on the gate host). The owner's shape_verify through an app's site MCP answered isError with the text 'shape: verification failed' and nothing else; shape_show for the same candidate returned an empty result (result=map[]). The real reason ('the base contract declares no effect cap; an uncapped run proves nothing') was only visible through the CLI (bashy shape show APP ID --json, verdict.detail). An agent working through MCP could not learn why verification failed or what to do. Expected (owner rule: every error names the cause and the fix): a failed shape_verify carries the verdict detail and the next call; shape_show returns the candidate with its verdict to a caller allowed to see it. To confirm at source first: bashy internal/agentos/mcp_site.go (how a failed verify result and the show result are rendered for the owner tier). Split out of b7391612, whose shaping defect is fixed.
