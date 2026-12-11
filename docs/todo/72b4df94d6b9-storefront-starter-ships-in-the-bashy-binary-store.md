---
id: 72b4df94d6b9
kind: feature
title: 'Storefront starter ships in the bashy binary: storefront.bsh with install and CLI verbs (follow-up to S4 132b48e36ed8)'
seq: 3907
status: done
priority: p1
labels:
    - starter
    - release
created: 2026-12-09T20:46:32.587617Z
assignee: claude-fable5.2-s837
sprint: 837
sprint_id: f5467ac6-d791-57fd-bfcf-f2cd3bff78f5
sprint_title: 'Every shipped starter works as designed and advertised: start, create, shape, share, today (six starters, one evidence record)'
closed: 2026-12-11T06:31:28.135725Z
closed_by: claude-fable5.2-s837
---

Owner, 2026-12-09: examples/storefront (Riverside Bikes) has no .bsh, so it is not embedded in the bashy binary and reaches only people with a source checkout, against the 12-08 rule that UX apps live in examples/ so every bashy user can shape their own. Add examples/storefront/storefront.bsh on the Today/Tasks pattern: bashy storefront install (registers the shaped app from the embedded copy), source DIR, orders/bookings [--json] from STOREFRONT_DATA, close ID through the running server, plus layout.go companions, the bashy-defaults row and the regenerated adapterembed mirror. Built with the artisan starter (db0e4553e698) on bashy branch artisan-starter; merged after rc.49 is cut.
