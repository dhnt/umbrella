---
id: 8b8219259947
kind: bug
title: bashy git commit keeps only the last -m; git joins every -m as its own paragraph
seq: 3758
status: done
priority: p0
labels:
    - git
created: 2026-12-06T09:37:39.456015Z
closed: 2026-12-06T09:48:39.911315Z
---

Agent wrote: git commit -m 'subject' -m 'body' (documented git: each -m is its own paragraph, joined by a blank line). The pure-Go git applet committed only the last -m, so a pushed commit's subject became the body's last line. Repro: git init; git add a; git commit -m 'first subject' -m 'second paragraph'; host git log -1 --format=%B shows only 'second paragraph'. Found 2026-12-06 on a hosted release train (history not rewritten; a follow-up commit states the subject). Fix the applet: join all -m values as git does; test per documented behaviour (multiple -m, -F, -m with -F refused, --allow-empty-message).
