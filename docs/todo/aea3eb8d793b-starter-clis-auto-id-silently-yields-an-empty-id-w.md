---
id: aea3eb8d793b
kind: bug
title: 'Starter CLIs: auto_id silently yields an empty id when the sha256sum adapter fails'
seq: 3972
status: todo
priority: p2
labels:
    - examples
    - cli
created: 2026-12-10T15:12:23.976469Z
---

Found by Sprint 824 S11. auto_id runs 'printf ... | "$runner" sha256sum | cut -c1-16'. When the sha256sum adapter could not build (fresh HOME, offline), it printed only an error, cut printed nothing, and the verb sent an empty id; the server minted a fresh id, so a repeated add was not idempotent and the failure was silent (owner rule: failures are loud). Make auto_id fail loudly on an empty digest (pipefail or an explicit check) in all five starters, with a test.
