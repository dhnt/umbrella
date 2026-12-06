---
id: 5df1a51f336f
kind: spike
title: 'OpenUI trial: shape the room card as OpenUI Lang with patch edits and compare with the HTML card'
seq: 3753
status: wontfix
priority: p2
labels:
    - ui
    - shaping
created: 2026-12-06T07:25:11.688222Z
sprint: 799
sprint_id: 58568d24-874a-578d-8485-34ec341efd98
sprint_title: OpenUI trial for shaping the UI (half-day spike)
closed: 2026-12-06T07:52:48.100467Z
---

Owner, 2026-12-05 late night: review github.com/thesysdev/openui to see whether bashy should adopt it for software shaping of the UI if it makes the work easier.

Read so far (Sprint 795 conductor, from the repo, README, spec and tags): MIT (Thesys), ~18.5k stars, packages released 2026-12-04. The model writes OpenUI Lang, a compact line-based UI language (name = Component(args)) validated against registered components (Zod props); renderers for React, Vue 3, Svelte 5, Angular, and a no-build browser bundle for CDN, iframe and plain pages. Editing surfaces send only the changed statements, merged by name (mergeStatements; name = null deletes). MCP only as a tool source; MCP Apps (SEP-1865) not mentioned. Spec 1.0 dated 2026-10-12 (a 1.1 label appears too).

Why it might help: a UI stored as a small validated text file is easier for agents to change and for shaping assertions to check than hand-written HTML/JS; patch edits match 'a person asks, an agent shapes'.
Concerns: JS runtime (workspace rule: new code Go, third-party only wrapped in a Bash# fence; the browser bundle would be vendored into the page since cards allow no external scripts); no MCP Apps story; young spec; generative-at-runtime model vs bashy's persistent, contract-checked apps.

Trial (half a day): (1) describe the room card (bashy internal/agentos/room_card.html, Sprint 795 story 63edc3dd) in OpenUI Lang with the browser bundle vendored; (2) make three shaping changes the owner would plausibly ask for (e.g. compact mode, show the sender's product, collapse long posts) as statement patches, each with a new failing-then-passing assertion; (3) do the same three on the HTML card; (4) compare change size, failures and what the assertions could check; (5) recommend. Constraints: no change to the shipping room card; trial code in a scratch branch or examples/; third-party JS only inside a Bash# fenced block per the workspace rule.

## Closed without the trial (2026-12-05, owner decision)

Will not do for now. A review against the shapeware spec found the trial would say little about shapeware: the room card is not a shapeware surface; OpenUI Lang is a new format with a React runtime (about 3.2 MB browser bundle), against the spec rules "no new formats" and "no page JS" for UI assets; and the open shapeware gap is checking a UI (acceptance by label and role, the UI envelope, the allowlist), not authoring one. Ideas worth keeping if this is picked up again: a registered component library as the allowlist, named statements as stable addresses for assertions and patches, and errors that carry a code, the statement and a hint. A later trial should use a shapeware page under `assets/ui/`, compare against HTML with stable ids and roles checked by `conform walk`, and have another vendor's agent make the changes.
