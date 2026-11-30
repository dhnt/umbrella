---
id: c98d37ceeb4a
kind: feature
title: 'M3: resolve command (owner-approved move + record)'
seq: 3386
status: todo
priority: p0
labels:
    - shapeware
created: 2026-11-30T21:40:55.548116Z
sprint: 766
sprint_id: 18a17f23-8120-571f-acab-1e0d20da0896
sprint_title: 'shapeware: supersede/conflict resolution MVP (declare, resolve, retire verbatim, check)'
---

'bashy shape resolve <contract> <new> --supersede <old> [--part fields] --restated-as <ID> --by <approver> --ruling <quote> --date <ISO>' (or 'conform resolve', the manager's choice, recorded in the story):
- moves the old assertion word for word into the Retired section as a blockquote;
- computes the hash and writes the record;
- refuses without --by and --ruling, and refuses when the old ID is missing or already retired;
- is idempotent.
Tests, including a byte-for-byte round trip against the nanopipe hand records. Parent design: umbrella todo f8690202. Repo: bashy and/or conform. Start on current heads (CLAUDE.md); root cause before any fix; public repo rules. Venue: unit tests on the dev box; heavy gates per the repo's rules.
