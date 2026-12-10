---
id: 35320d709ee6
kind: bug
title: Shipped shape CLI path fails for a cli app that the solo gate row passes
seq: 3704
status: wontfix
priority: p1
labels:
    - shaping
created: 2026-12-05T17:34:52.162559Z
sprint: 797
sprint_id: 455dfa19-e0e1-5945-8e7b-2457d28f106d
sprint_title: Shape button, decision page and Riverside Bikes live tests (moved out of Sprint 795)
closed: 2026-12-10T16:46:31.195327Z
---

A dry run on the dev box with the installed bashy (main 4db9c154), a throwaway home and the hand-made Saturday change (shape wish --from) found four things the solo gate row cannot see: the gate verifies and approves through an in-process shape.Service with a fixture verifier and activator, not through bashy shape verify/preview/approve.
1. verify refuses a non-Go test argv unless it is an absolute executable outside the candidate (yoke pkg/shape/verify/program_go.go). The app's own `bashy dag -f spec/dag.md test` cannot be the gate; an external checker script had to be written. The error does not say how to make one.
2. A build argv that starts with bashy exits 126: "bashy: retained released control plane unavailable for this selected image" (bashy internal/agentos/shape_slot.go), for both `bashy -c ...` and `bashy go build ...`. A plain go build fails because the frontend assets come from the app's dag. It worked only with an external script running `bashy dag -f spec/dag.md build`. Cause of the 126 for `bashy go build` not identified.
3. preview of a cli app runs the binary with --help; an app without --help (riverside prints "unknown command --help", exit 1) fails preview after verify passed.
4. shape wish files its tracking todo in the todo store of the repository containing the current directory (it wrote into the umbrella's docs/todo when run from there; removed). If that item goes missing, verify exits 1 with verdict pass=true, the candidate stays "ready", and preview refuses.
Fixes: the product for 1-3 (the error rule) and 4; the gate's solo row should drive bashy shape verify/preview/approve as shipped. Real tests were stopped by the owner (todo f78d9c0c), so this waits with them.
