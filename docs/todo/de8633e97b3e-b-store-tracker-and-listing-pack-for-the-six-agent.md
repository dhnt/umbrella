---
id: de8633e97b3e
kind: doc
title: 'B: store tracker and listing pack for the six agent tools and their siblings'
seq: 3858
status: done
priority: p1
labels:
    - docs
created: 2026-12-08T21:18:24.113838Z
assignee: claude-opus5.5-s813
sprint: 819
sprint_id: bd1058d3-135f-5388-95c4-edbcb2394de8
sprint_title: Bashy CLI and MCP discovery across agent clients
closed: 2026-12-09T13:13:09.280399Z
closed_by: claude-opus5.5-s813
---

Sprint 819 item B; plan docs/sprint-819-master-execution-plan.md. Fill the store tracker from each vendor's current documentation (store, submission route, status, date read). Write one source for the listing copy. Prepare each store's package or metadata, the MCP Registry entry included, and bring the Sprint 772 hosted packages to the approved pitch. Closes when no tracker row says 'to inventory' and each prepared package passes its store's own validation. Nothing is submitted.

PREPARED 2026-12-09 (prep only; nothing submitted, uploaded or published): tracker in `docs/sprint-819-master-execution-plan.md` filled for all 12 rows (store, submission route, requirements, status, vendor URL and date read 2026-12-09; no 'to inventory' left). One copy source: `docs/listing-copy-source.md`. Prepared packages and metadata: `docs/listings/` (per-store directories, MCP Registry `server.json` for `io.dhnt/bashy` included; Sprint 772 hosted packages renamed to the approved pitch in the prepared `listing.json` files). Validation: `claude plugin validate --strict docs/listings/claude-code` passed; all pack JSON parses; registry `server.json` field checks pass; portal-only checks for the other stores are recorded in `docs/listings/README.md` and run at submission in story C. Listing and submission wait for story C, the owner's go per store, and acceptance of Sprint 820.
