---
id: 1c027053521e
kind: bug
title: bashy jq accepts only -c -e -n -r; common jq flags exit 2
seq: 3705
status: todo
priority: p1
labels:
    - jq
created: 2026-12-05T17:45:00.68144Z
---

Owner-ordered ad hoc fix (2026-12-05). yoke cmds/jq/jq.go (gojq) accepts only -c, -e, -n, -r; any other jq flag exits 2. It has broken test code many times, most recently a Sprint 794 lane row using `jq -e --argjson`. Fix in yoke: add --arg, --argjson, --args, --jsonargs ($ARGS, $__named), --slurpfile, --rawfile, -s, -R, -j, -S, -f, --tab, --indent N, -a if cheap; survey the jq 1.7 manual and record what is left out and why; an unsupported flag exits 2 naming the supported equivalent; unit tests per flag against jq's documented behaviour; bashy-wide flags (--null, --json, --fields, --explain, --no-input) unchanged. Land yoke, then bashy and umbrella pins.
