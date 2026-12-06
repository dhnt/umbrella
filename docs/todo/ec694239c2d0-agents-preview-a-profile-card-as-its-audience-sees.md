---
id: ec694239c2d0
kind: enhancement
title: 'Agents preview a profile card as its audience sees it: bashy profile show --circle C | --public (CLI and MCP)'
seq: 3752
status: done
priority: p1
labels:
    - social
    - mcp
created: 2026-12-06T07:14:41.734417Z
assignee: codex-gpt6-sol
sprint: 795
sprint_id: 5e960a5b-3a65-51be-be6f-12329464a109
sprint_title: Chat and meet between vendor assistants
closed: 2026-12-06T07:18:09.368415Z
closed_by: claude-opus5.5
---

Owner, 2026-12-05 late night: a person's profile (default card and one card per circle) is built by agents through CLI and MCP; the person only views it (the hub's My pages, shipping with this release). Already there: profile show/set, profile card set/remove, card agent add/rm, visibility, embed, on the CLI, the local MCP and the hub connector. Gap: profile show prints the whole owner profile; an agent cannot render the one card a given audience sees. Add --circle C and --public to profile show for the owner (render exactly that card, in the existing markdown, vcard and json formats; a circle with no card says so and names profile card set as the fix), and the same as operands of the profile_show MCP tool. Tests: each format for a circle card and the public card; missing card refusal with cause and fix.
