---
id: fdee0e6a2b16
kind: test
title: 'S227 relocation acceptance: a clean checkout at the bashy-managed location passes the contained self-build gate'
seq: 4165
status: todo
priority: p1
labels:
    - bashy
    - release
    - relocation
created: 2026-12-12T13:33:37.605342Z
sprint: 227
sprint_id: cc25b800-fc53-5591-affd-5068d8bb3c26
sprint_title: 'Bashy is all you need — a simple offline bashy image: download bashy, bashy image build, bashy podman run your Bash# script with --network=none, on every OS'
---

Owner 2026-12-12: relocation as the acceptance at the end of this sprint.

A clean clone of dhnt/bashy (with its submodules, hydrated by bashy git) is made by bashy itself at the location bashy uses for every user, not under ~/projects/poc. Location (owner, 2026-12-12): $BASHY_HOME/src/<host>/<org>/<repo>, the Go module path, through bashy src fetch: ~/.bashy/src/github.com/dhnt/bashy for the stack. From that checkout, PATH holding only bashy, the contained self-build gate passes: image roll, fixed point, dist, receipt, inventory. This proves the build depends on nothing in the old working tree.

The full path removes the name clash (dhnt/bashy and qiangli/bashy are both bashy). If S849.1 (the host/org/repo layout in bashy src) has not landed when this runs, the checkout is made at that path by bashy git directly and the gate runs from there.

The old ~/projects/poc/umbrella is not touched by this story; its retirement is in the dogfood-layout sprint.
