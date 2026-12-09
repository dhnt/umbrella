---
id: fd090210be37
kind: enhancement
title: 'Wish: date -v (BSD relative adjust, e.g. date -v+7d +%F) in bashy''s pure-Go date'
seq: 3909
status: todo
priority: p3
labels:
    - coreutils
created: 2026-12-09T20:57:50.486629Z
---

2026-12-09, while smoke-testing the storefront bookings verb on macOS, an agent wrote date -v+7d +%F (the macOS/BSD spelling). bashy date refused it: unknown shorthand flag v. GNU date -d '+7 days' works. Recorded as a wish under the agents-are-the-customer rule (BSD, not GNU, so not a p0 applet defect); build only if it recurs.
