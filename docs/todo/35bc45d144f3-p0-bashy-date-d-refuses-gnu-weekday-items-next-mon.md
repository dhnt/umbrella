---
id: 35bc45d144f3
kind: task
title: 'p0: bashy date -d refuses GNU weekday items (''next monday'', ''monday'')'
seq: 3943
status: todo
created: 2026-12-10T09:19:18.298874Z
---

Seen 2026-12-10 (Sprint 824, writing the storefront contract). bashy date -d 'next monday' +%F exits 1: 'invalid date ... (supported: RFC 3339, @EPOCH, YYYY-MM-DD, relative items such as 6 hours ago, yesterday, +2 days)'. GNU date documents day-of-week items ('monday', 'next monday', 'last friday') under Relative items / Day of week items. Expected: the date of the next Monday, as GNU prints. Check: a test per spelling against GNU coreutils behaviour (owner rule: legit flag refused = p0). Workaround used: +7 days with a Sunday skip.
