---
id: a6cd6b4c26a9
kind: bug
title: Hosted OAuth sign-in step shows the marketing landing page with no context (no 'Sign in to let <client> use bashy')
seq: 4075
status: todo
priority: p1
labels:
    - oauth
    - hosted
created: 2026-12-11T08:01:26.377612Z
sprint: 839
sprint_id: 9d741984-c54d-57c4-a4ba-d666dd7e18e6
sprint_title: 'Agent store distribution: bashy MCP in Claude Code, OpenCode and the MCP Registry (public beta); other stores held'
---

Found 2026-12-11 during the Sprint 839 hosted-connector check: /authorize -> /cloud/signin?next=... sets cloudbox_login_next and redirects to the landing SPA, which renders the full marketing page; the owner read it as 'a mess' and did not know what to do. The flow itself works (return path kept; consent and callback succeed). Fix: when cloudbox_login_next holds an /authorize request, the landing renders a focused sign-in card naming the client (client_id metadata name) and the scopes being requested.
