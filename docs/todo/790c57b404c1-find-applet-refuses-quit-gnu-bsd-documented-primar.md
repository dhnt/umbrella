---
id: 790c57b404c1
kind: bug
title: find applet refuses -quit (GNU/BSD documented primary)
seq: 3886
status: todo
priority: p0
labels:
    - coreutils
created: 2026-12-09T13:31:56.529742Z
sprint: 821
sprint_id: 7654b196-07b4-5f9f-9d4d-9eff66d5326b
sprint_title: 'Secure release II: if the hub is taken over'
---

Agent wrote: find DIR ... -quit (a documented GNU findutils and BSD find primary: stop after the first match). bashy find answers: find: unknown predicate '-quit', exit non-zero. Seen 2026-12-09 while the conductor dry-ran the licensed harness (scripts/profile-d-do.sh prepare --dry-run) under bashy, where find resolved to the applet. Repro: bashy find /tmp -maxdepth 0 -quit. Expected: same as GNU find, exit at the first match with status 0. Fix in the find applet with a test against the documented behaviour (owner rule: a legitimate-flag refusal is p0).
