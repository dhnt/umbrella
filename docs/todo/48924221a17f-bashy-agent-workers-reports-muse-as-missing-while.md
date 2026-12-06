---
id: 48924221a17f
kind: bug
title: bashy agent workers reports muse as missing while the Meta assistant is signed in
seq: 3734
status: wontfix
priority: p2
labels:
    - agents
created: 2026-12-05T22:12:36.757904Z
closed: 2026-12-06T01:58:31.684614Z
---

Seen 2026-12-05 on the dev box, bashy 4f2dfb1: `bashy agent workers` printed "muse  missing  no subscription login; sign in with the vendor CLI ..." while muse was signed in: `bashy chat --agent muse --read-only --json -m "Reply with the single word OK."` ran muse 1.4.4 ($HOME/Library/Caches/bashy/bin/muse/1.4.4-R5419.1/muse exec ...) and returned exit_code 0, output "OK"; a muse-spark1.3 weave run was live on the same host at the time. Cause: not yet traced; the check's probe for a Meta sign-in does not see the login muse itself uses (`muse auth status` is not a muse verb: it answers "expected \`auth set\`"). Reproduction: on a host where a one-shot muse call succeeds, run `bashy agent workers` and read the muse row.

## Triage, 2026-12-05 night (owner's go on the revised plan)

Closed as merged into story 71b47dcab16e (Sprint 795). Its acceptance carries this item.
