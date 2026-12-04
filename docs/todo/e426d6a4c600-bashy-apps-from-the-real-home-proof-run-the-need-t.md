---
id: e426d6a4c600
kind: bug
title: 'bashy apps, from the real-home proof run: the need text reaches no query; the first estimate comes from a dry run; the text preview omits command and digest; search door with several providers'
seq: 3534
status: todo
priority: p2
created: 2026-12-04T02:31:24.366449Z
---

Found 2026-12-03 by the Sprint 781 B6 proof run in a real bashy home (bashy main 941ae508). (1) The NEED text ('public data API with no account') enters no query; only profile topic labels do. (2) The estimate shown before the first live discover was 924 ms, taken from the dry run's history; the live run took 26 s. Dry runs must not feed the duration history of the real stage. (3) 'apps add NAME --dry-run' in text form prints only 'add: preview' without the command or the digest the JSON form carries. (4) With several search providers registered and none chosen, the search door fails with 'ambiguous search providers ... pass --provider NAME'; discover should use the person's chosen default or name the exact command to choose one. (5) The inventory door exited 1 in the real home (reason not captured). Separate, about that machine and not the product: several search provider registrations in the home point at a script in a temporary directory that no longer exists (exit 127), probably left by an earlier test that registered providers from a temporary path; find which test or setup step does that and make it register from a durable path, or not in the real home at all. Also disclosed: during diagnosis the worker made one direct 'bashy search' call with no provider and the key-based backend answered (one query), which broke the run's no-paid-call rule; a run that must not spend should have a switch that refuses key-based backends.
