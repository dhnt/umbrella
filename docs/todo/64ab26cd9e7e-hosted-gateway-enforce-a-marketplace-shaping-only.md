---
id: 64ab26cd9e7e
kind: requirement
title: 'Hosted gateway: enforce a marketplace shaping-only tool profile'
seq: 3475
status: done
priority: p0
labels:
    - hosted
reporter: codex
created: 2026-12-02T22:17:25.707337Z
assignee: codex-gpt6-astra
sprint: 772
sprint_id: 236075b7-a000-5527-83f5-aea5f943fde6
sprint_title: Tessaro marketplace readiness for OpenAI and Anthropic
closed: 2026-12-03T01:10:37.692554Z
closed_by: claude-opus5.5-s773
---

Sprint 772 qualification: public OAuth mcp:read and mcp:write scopes do not specify a shaping-only client surface. Add a public client profile or scope that lists and permits only shape_list, shape_show, shape_diff, shape_wish, shape_verify, shape_preview, shape_approve, shape_undo, apps_list, app_open and shaping-bound approve. Refuse excluded tools on tools/call as well as hiding them from tools/list; bind approve to shaping requests in the sample workspace. Discovery must expose only approved sample apps, with no host administration. Publish readOnlyHint and destructiveHint for the kept tools. Verify using a fresh scoped reviewer connection on the fleet mirror after the release window; production qualification remains with the release train. See docs/tessaro-qualify-772.md.
