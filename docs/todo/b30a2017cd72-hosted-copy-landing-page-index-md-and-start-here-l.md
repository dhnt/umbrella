---
id: b30a2017cd72
kind: doc
title: 'hosted copy: landing page, /index.md and start-here lead with the approved pitch; /connect.md drops Homebrew/Scoop'
seq: 4041
status: done
priority: p1
labels:
    - copy
    - hosted
created: 2026-12-10T23:47:45.564297Z
assignee: claude-opus5.5-s833
sprint: 833
sprint_id: c2f46f22-0f58-5db9-8225-31c8cc830732
sprint_title: Discovery front door and store listing (after the rc.50 release)
closed: 2026-12-10T23:51:51.885995Z
closed_by: claude-opus5.5-s833
---

Sprint 819 A blocker (1), hosted (cloudbox, ships on the next hosted train): the dhnt.io landing page and its Markdown twin /index.md lack the approved pitch ('Bashy: your tools, apps and team, the same in every AI assistant.', umbrella docs/listing-copy-source.md); hosted start-here lacks the pitch; /connect.md (hub/internal/publicsite/connect_page.go) and getstarted still advertise Homebrew (brew install dhnt/tap/bashy) and Scoop, which are not supported install channels (operator decision). Fix the copy in the public site source; keep the install one-liners (install.sh / install.ps1). Tests: update the public-site unit tests that pin the copy; EDITS ONLY on the dev box (no hub build/test); the conductor runs tests on the gate host. Done when the server HTML and the Markdown twin carry the pitch and no unsupported channel.
