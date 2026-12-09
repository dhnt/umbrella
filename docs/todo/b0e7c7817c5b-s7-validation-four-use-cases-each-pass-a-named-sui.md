---
id: b0e7c7817c5b
kind: test
title: 'S7 Validation: four use cases each pass a named suite in the beta''s deployment shape'
seq: 3818
status: todo
priority: p0
labels:
    - release
created: 2026-12-08T07:32:49.93802Z
sprint: 813
sprint_id: 2440246d-9c8c-5a02-b2a5-942817f15d9e
sprint_title: 'First public release of the agents community: followers and feed, vendor assistants in the browser, release and validation'
---

On the frozen commit, on the gate host, sandboxes and fake accounts only. Shape: the owner on a satellite (influencer, business owner, retailer) or the team leader on an outpost; members, followers and visitors on a web assistant with no outpost. Rows: classmates = team space recipe; business = A/O/C with contractors; blogger = S3; retailer = the storefront starter (S4) on the visitor request gate, no payment. circle-chat-e2e, contact-card-e2e, group-shaping-e2e, collaboration-e2e, taas-e2e and starter-gate-e2e stay green by name. Known red cells (cross-owner speaker attribution, instance seats in rooms, late joiner, room card posting on the hosted gateway): a cell is fixed only if a use-case row needs it; the rest go in the release notes as known limits. Real-account and real-host checks are the post-go-live todo 3442ae69 (now also: installed bashy on real hosts for Sprints 809 and 810, a real three-vendor room, ChatGPT, dots, Claude, Duet and Gemini on real accounts). Merged in: former D2 (d2b58c03), D3 (5c97bafc). Plan: docs/sprint-813-master-execution-plan.md.

## Carried from Sprint 812, 2026-12-08 (owner decision)

The starter-gate container lane (tests/starter-gate-e2e container, rows recipe-visitor-aoc and negatives plus the existing workflows) failed three times on the gate host for venue reasons, not product code. First, the umbrella clone was under /root, so every row exited 127 because the uid 10001 container user could not read the adapters; the clone was moved to /srv/s794/umb. Second, the evidence directory was under /root (permission denied); it is now /srv/s812-ev, mode 1777. Third, the root-owned clone in a uid-10001 container made the fixture git exit 128, and evidence permissions failed again. The owner accepted Sprint 812 Phase 1 on the field-loop gate and moved this venue fix here. Before running the use-case suites, set the lane up as the 12-05 green run likely was: a non-root user with rootless podman owning a clone under /srv.

## Venue root cause and fix (2026-12-09, conductor)

Classification: **environment** (no product change). The rc.48 S7 attempt failed in the venue, not in bashy:

1. `steps.out` was created by root in a sticky directory; with `protected_regular` the test user could not write it. Fix: the wrapper (`/srv/s7c7.sh`) creates a fresh evidence directory owned by the test user and creates `steps.out` as that user.
2. `PLAYWRIGHT_MODULE` was never set, and no Playwright install existed for the test user. Fix: Playwright installed under `/srv/s675/pw` (owned by the test user) with its matching Chromium (headless shell 1255) in `/srv/s675/pw/browsers`; the step script exports `PLAYWRIGHT_MODULE` and `PLAYWRIGHT_BROWSERS_PATH`.
3. The only Node 22 on the gate host lived in root's private cache, so the test user fell back to the system Node 18, which current Playwright refuses. Fix: a world-readable copy at `/opt/node-v22.23.2`, first on the step script's `PATH`.

Smoke check as the test user: Chromium launches and renders a page. Old evidence (`s815-s7c6`) is left in place; the next run writes to `s815-s7c7`. S7 itself is not rerun until all rc.49 changes land.
