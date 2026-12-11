---
id: 2bba1d44ac39
kind: task
title: 'Google: Gemini Connected Apps (Gemini app and Search) preview application'
seq: 4079
status: todo
priority: p2
labels:
    - discovery
    - store
created: 2026-12-11T08:14:13.679697Z
sprint: 839
sprint_id: 9d741984-c54d-57c4-a4ba-d666dd7e18e6
sprint_title: 'Agent store distribution across all vendors: Anthropic, OpenAI, Google, Meta, OpenCode, ZCode and the MCP Registry (public beta tracking)'
---

Held 2026-12-11. Requires applying for the preview, then Google Connected Console onboarding (docs/listings/gemini-connected-apps). Conditions: beta privacy notice + terms live; owner applies (identity/consent) with the company account.

## 2026-12-11 preview application submitted

The owner submitted the Connected Apps Platform preview interest form (general waitlist route; the owner's old Play developer profile was removed by Google, so the Play Console route was not used). Answers: Server-Side MCP for the Gemini app, endpoint https://ai.dhnt.io/mcp, public, text only, ready now, category Productivity, live on other platforms. Google contacts selected partners only; no fee is documented; the docs do not mention the Gemini agent or minis.

Gaps to close if selected (from developers.google.com/connected-apps, read 2026-12-11): Google asks that refresh tokens are not rotated ("Persistent Linking") — check the hub's refresh-token behaviour; domain verification file at https://ai.dhnt.io/.well-known/google-connected-apps; allowlist the oauth-redirect*.googleusercontent.com redirect URIs; seeded test accounts with 2FA off; 512x512 icon, under-30-word description, 3 capabilities and 3 example prompts.
