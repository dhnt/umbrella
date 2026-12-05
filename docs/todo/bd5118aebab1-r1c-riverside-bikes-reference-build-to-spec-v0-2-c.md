---
id: bd5118aebab1
kind: task
title: 'R1c: Riverside Bikes reference build to spec v0.2 (closed-day booking)'
seq: 3635
status: done
priority: p1
created: 2026-12-05T03:12:09.162346Z
assignee: muse-ember
sprint: 794
sprint_id: c6c603c6-6f3e-5660-9443-ccf80abfb72e
sprint_title: 'Riverside Bikes: shaping with three real agents from public specs, and a genie-driven workflow gate'
closed: 2026-12-05T03:23:11.039525Z
closed_by: claude-opus5.5
---

Update the reference build to spec v0.2. Clone https://github.com/dhnt/riverside-bikes into the workspace and check out branch runs/reference (92f0b06); merge main (651697c, spec v0.2) into it. v0.2 adds one rule and assertion B-09 (spec/CONTRACT.md 'Shop data' opening-hours rule and 'Bookings'): a booking on a day the shop is closed by its opening hours is refused with 'error: the shop is closed on DAY; the next open day is NEXT' (exit 1). Day ranges like Sun-Mon wrap through the week.

Also fix the known Windows defect while there: cmd/riverside/server.go serverAlive uses proc.Signal(syscall.Signal(0)), which Windows does not support; make liveness portable (a loopback TCP dial to the recorded port is enough) and remove the Signal(0) call. Add Go unit tests for the opening-hours parser (single day, range, wrapping range, closed entry) and for next-open-day.

Done when: from the repo root, bashy dag -f spec/dag.md build and bashy dag -f spec/dag.md test pass all 38 assertions; from spec/, bashy conform mutate CONTRACT.md --path ../bin --fresh-home reports its killed fraction (record it); GOWORK=off go test ./... passes. Do not change spec/. Commit on runs/reference; do not push.
