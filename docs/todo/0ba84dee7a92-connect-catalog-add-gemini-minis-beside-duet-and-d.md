---
id: 0ba84dee7a92
kind: feature
title: 'Connect catalog: add Gemini minis beside Duet and dots (recipe per surface, vendor sources, fake-gateway check)'
seq: 4062
status: done
priority: p2
labels:
    - gateway
    - vendor
created: 2026-12-11T06:27:31.662568Z
assignee: claude-fable5.2-s837
sprint: 837
sprint_id: f5467ac6-d791-57fd-bfcf-f2cd3bff78f5
sprint_title: 'Every shipped starter works as designed and advertised: start, create, shape, share, today (six starters, one evidence record)'
closed: 2026-12-11T06:37:48.275184Z
closed_by: claude-fable5.2-s837
---

Sprint 837, from the typical team case (790c0f68): C's phone assistant is Gemini minis. Google announced the Gemini agent and its minis on 2026-12-09 (personal and team minis in preview, web and mobile, MCP connectors on some plans). bashy's connect catalog has gemini and spark entries and none for minis, so `bashy connect --gateway minis` and the tailoring by client name have nothing to go on.

Do: add a `minis` entry to bashy internal/agentos/connect_recipes.yaml beside duet and dots, reusing the Gemini connector in the same account, one row per surface, each with its level and a vendor source link. Claim only what the vendor's own pages state; record as unverified what only third-party write-ups say (one says external connectors work on personal minis and not on team minis). Level stays docs-claim until a fake-gateway client named minis passes the seat tools; the live re-check is post go-live. Update the kb page use-dhnt-from-your-vendor-assistant from the same source, and regenerate any embedded mirror in the same commit.

Acceptance: the catalog tests pass with the new entry; `bashy connect --gateway minis` prints the recipe; a fake-gateway client named minis passes the chat, room and room card tools as duet and dots do.

House rules for the worker: this is a dev box. Do NOT run `go test`, containers or VMs here; run only `go vet ./internal/agentos/` and `go build -o /dev/null ./cmd/bashy`. The conductor runs the tests on the gate host. Check the vendor's own pages with `bashy fetch` or `bashy browser fetch` before writing a claim, and put the page address in `sources`. Small change, data and the one kb page only. Public repo: no host names, logins, addresses or home paths.
