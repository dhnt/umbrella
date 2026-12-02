---
id: d652acf2d13a
kind: task
title: 'K1: ai.dhnt.io/kb, /kb/<slug>, .md twins and /kb/index.json generated from bashy kb/defaults at the pinned bashy release (generator + drift check like /connect); pages show verified date and bashy version; dhnt.io/kb redirects. Hosted repository; public wire contract here. Plan docs/sprint-770-plan.md.'
seq: 3413
status: done
priority: p0
labels:
    - onboarding
created: 2026-12-01T17:22:56.501802Z
weave: 82
assignee: codex-gpt5.6-sol
sprint: 770
sprint_id: 197a5dd2-41c4-5e21-a619-fb8dc8667075
sprint_title: 'Easy onboarding P0: free first agent and one kb everywhere (ai.dhnt.io/kb = bashy kb = GitHub = local)'
closed: 2026-12-01T18:41:20.743571Z
closed_by: codex-gpt5.6-sol-d
---

## Delivery note (conductor, 2026-12-01)

Hosted-repo work: do it in a fresh private cloudbox worktree off `origin/dev` (sibling of the umbrella
checkout; never the shared cloudbox checkout), push a branch `s770-k1-kb`, and report it. Pattern to
copy: the `/connect` page (`hub/internal/connectcatalog` generator + committed generated JSON +
`-check` drift mode + `make connect-catalog-check`; `hub/internal/publicsite/connect_page.go`).
Source: the umbrella's `bashy/kb/defaults` (index.md + pages/*.md with YAML frontmatter: id, title,
description, type, tags, status, evidence, updated). Generate at an explicit bashy revision (the
release tag once R ships; until then a commit) into committed data under `hub/internal/publicsite/`.
Serve: `/kb` (index: title + description + type, grouped by tag), `/kb/<slug>` (HTML, same chrome as
/connect), `/kb/<slug>.md` (the page markdown), `/kb/index.json` (slug, title, description, tags,
updated, status, bashy revision). Each page shows its verified date (`updated`/evidence) and the bashy
revision, and a footer: "Also: `bashy kb show <slug>` · GitHub link at the revision". Only status
candidate|validated pages; never pages marked draft/superseded. Page tests (publicsite) and route
goldens; hub tests run on the gate host. Public content only (kb/defaults is public by rule).

## Owner goal (2026-12-01): one address

`/kb` lists `start-here` first; `/kb/start-here` is the map every other page is reached from.
