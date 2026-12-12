---
id: caeb237517fb
kind: task
title: 'Baseline 4/4: freeze: umbrella gitlinks at the heads, one baseline tag, evidence record'
seq: 4124
status: done
priority: p1
created: 2026-12-11T22:08:09.092775Z
assignee: claude-opus5.5-s843
sprint: 843
sprint_id: 1c79827b-6c99-56d9-9c66-a376aa9ae68e
sprint_title: Clean baseline and code freeze before the dhnt/bashy rename
closed: 2026-12-11T22:47:20.112761Z
closed_by: claude-opus5.5-s843
---

After stories 1-3 and 31e0193a: umbrella pins = origin heads; tag the umbrella baseline; record the evidence; this is the start point for developing bashy and cloudbox through the software-shaping workflow (owner, 2026-12-11).

## Closed, Sprint 843 (2026-12-11)

Freeze: umbrella 11146e03 pins every submodule at its default-branch head (19 checked against origin); cloudbox main = dev = 83ab3350; tags baseline-2026-12-11 on the umbrella and on cloudbox. Owner direction 2026-12-11: this baseline is where bashy and cloudbox start being developed through the software-shaping workflow (dogfooding).

Tag position (Sprint 844, f24a0d7d): `baseline-2026-12-11` is an annotated tag (object 221252546) on umbrella commit d0c3c1c12. The umbrella commits after it are docs only (`git diff --name-only baseline-2026-12-11 main` lists nothing outside docs/): board story updates, auto-filed feedback reports and the Sprint 844 filing. The published tag was not moved; its gitlinks are the baseline pins.
