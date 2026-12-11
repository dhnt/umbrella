---
id: b0e7c7817c5b
kind: test
title: 'S7 Validation: four use cases each pass a named suite in the beta''s deployment shape'
seq: 3818
status: done
priority: p0
labels:
    - release
created: 2026-12-08T07:32:49.93802Z
assignee: claude-opus5.5-s832
sprint: 832
sprint_id: 4225137f-3c67-57cd-a679-1699688b4076
sprint_title: Fix all known bugs and cut bashy/outpost rc.50 + cloudbox train (no features)
closed: 2026-12-11T06:57:09.649515Z
closed_by: claude-opus5.5-s832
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

## rc.49 run, 2026-12-10 (conductor claude-opus5.5-s813): RED on a product defect; stopped after three attempts

Candidate: bashy 92fb232f (promoted v1.0.0-rc.49), yoke 131464e7, coreutils 2daaaa06, sh 9b47c19e, outpost c52662e8, ycode 2366c883, umbrella 7f819196; gate host, test user, sandboxes and fake accounts.

| Suite | Result | Cause |
|---|---|---|
| group-shaping | PASS | after venue fixes (standalone Python with its libs; rootless podman cgroupfs) |
| circle-chat | PASS (318 s) | after the documented test image (glibc + git + curl + sleep); first runs used an image without curl (venue) |
| contact-card | PASS (137 s) | same image fix |
| starter-gate (container) | FAIL | **product defect, p0 todo 1fb761a2**: `bashy chat read` of another owner's post calls fleet.OwnedOutpost -> GET /api/v1/peers, which the master-mode hub does not serve (404) and the starter-gate fake does not serve; yoke 17bac82c (12-05), regression vs rc.47, ships in rc.48-dev and rc.49. 17 occurrences; explains admin_asks_contractor and request failures; the 5 negatives then fail "for an unrelated reason". Second, separate failure not yet root-caused: team-triage cannot `todo show` the item it filed (fb-25a8b77cda38), visitor_question. Expected-by-design FAILs seen: before_change price contract, questions-off row, no-owner-delegation mutation. |
| collaboration | BLOCKED | **test defect**: requires examples/whiteboard/browser-test.mjs, deleted by bashy 93a5de97 (2026-11-13); root cause on todo be9b532f |
| taas (x3) | not run to a verdict | venue: GROUP_SHAPING_BIN needs a prebuilt `adapter-llm` too; third venue attempt, stopped per the three-failures rule |

Evidence on the gate host: /srv/s813-s7c8, /srv/s813-s7c9, /srv/s813-s7c10. Next: fix 1fb761a2 in yoke with a master-mode fake test, root-cause the team-triage todo show failure, fix the collaboration suite, add adapter-llm to the taas venue, then rerun S7 on the next candidate (rc.50).

## rc.50 run, 2026-12-10 (Sprint 832): RED on two product regressions

Candidate: promoted v1.0.0-rc.50 (bashy dda01aeb, yoke fe9fafeb, coreutils d00c23ef, outpost c52662e, ycode 2391c750); gate host, test user, venue /srv/s675/umb, image localhost/s7-e2e-base:rc49, fakes only. Evidence: /srv/s832-s7 on the gate host (steps.out lists every step). Controls ran in the same venue with rc.49 (bashy 92fb232f, yoke 131464e7, coreutils 2daaaa06, ycode 2366c883) in an umbrella-shaped worktree tree.

| Suite | rc.50 | rc.49 control | Classification |
|---|---|---|---|
| group-shaping | FAIL: the owner's `shape status` lists no candidate after a member's wish | PASS | **product regression**, p0 todo 9b3d9d30 |
| circle-chat | FAIL (26 cases: direct chat, shared meet, git chat/meet P2/P3, late joiner, unseated sender) | PASS (383 s) | **product regression**, p0 todo 6ff6d72c |
| contact-card | PASS (145 s) | (not needed) | green |
| taas, taas-t1t2, taas-ledger | PASS (33/34/34 s) after the venue fix of 035f16d2 | (not needed) | green |
| starter-gate (container) | FAIL; admin_asks_contractor now PASS (1fb761a2 fixed). Still red: harness_question (harness did not ask / timed out, live model gpt5.6-sol), visitor_triage_candidate, owner_approval, dispatch_zero_model; negatives no-approval, no-identity, no-owner-delegation, start-cap, answering-no-delegation | negatives fail identically (pre-existing / by design per the rc.49 record); main rows did not run in the control (the gate requires the umbrella go.work active; the control tree symlinks it) | negatives pre-existing; the main-row reds are **unclassified** (no valid control) |
| collaboration | BLOCKED: "signed tuwunel is not installed locally; no downloads in this gate" | n/a | **venue**: the browser runner is fixed (be9b532f); the gate host needs the signed tuwunel binary installed for the test user |

S7 cannot be accepted on rc.50: group-shaping and circle-chat regressed against rc.49 in the same venue. Next: root-cause both by bisecting the pins on the gate host; install signed tuwunel in the venue; rerun starter-gate main rows with a valid rc.49 control (a real umbrella checkout at the rc.49 pins, not symlinks).

## rc.51 candidate, final S7 table, 2026-12-10 (Sprint 832)

Candidate under test:
- bashy branch review/s832-rc51: be342b93, which is main 38f423ec plus the bbb5fdd8 pin bump plus the 26dc9d08 test fix. Its starter-gate visitor row was re-checked at 706ea021.
- yoke 218f93fc (includes the 6ff6d72c read-after-send fix), ycode e0d10ef, coreutils d00c23ef, bash 9b47c19e, outpost c52662e8.

Venue: the gate host, the S7 test user, fakes only. Starter-gate ran as the container lane from a real umbrella checkout at these pins, with go.work active and no replaces. Evidence directories on the gate host:
- /srv/s832-rc51: rc.51 candidate lane
- /srv/s832-main and /srv/s832-fix: main 38f423ec and the fix-branch runs
- /srv/s832-bis: 5ec8b72f^ visitor runs, collaboration on yoke 9bd09068, verifier diagnosis
- /srv/s832-ctl49 and /srv/s832-s7: rc.49 control and rc.50 S7

"Fresh" means run on the candidate in this pass. "Reused" means passing evidence whose inputs this candidate does not change.

| Suite / row | Result | Run | Evidence / cause |
|---|---|---|---|
| group-shaping | PASS, 78 ok | reused, at 38f423ec | The later bashy 604e34c8 is limited to bashy's own adapter re-entry under a pinned entry, and is covered by TestShapeSlotPinnedEntryAdapterReentryWithoutRetainedRelease. The rc.50 regression 9b3d9d30 is fixed by 38f423ec. |
| circle-chat | PASS, 43/43 | fresh, at be342b93 | The rc.50 regression 6ff6d72c is fixed by yoke 218f93fc. |
| collaboration | PASS (Matrix real signed service, whiteboard, brainstorm, concurrent isolation, idempotent setup) | fresh, at 38f423ec + yoke 9bd09068 (33 s) | The signed tuwunel 1.9.4-bashy.2 is installed for the test user through `bashy tool install`; its sha256 matches the pinned asset. Matrix was red on rc.49, rc.50 and main: tool install truncated the running binary ("text file busy"), pre-existing product defect 0924dc0c, fixed by yoke 9bd09068. Venue preconditions: GOWORK=off, and the desk kit/chart modules in the local module proxy. |
| contact-card | PASS | reused, rc.50 (inputs unchanged) | /srv/s832-s7 |
| taas, taas-t1t2, taas-ledger | PASS | reused, rc.50 (inputs unchanged) | /srv/s832-s7 |
| starter-gate: recipe-solo, recipe-solo-no-owner-delegation | PASS | fresh, be342b93 | The owner_approval FAIL inside no-owner-delegation is that negative's expected outcome; rc.50's "owner_approval red" was this misread. |
| starter-gate: harness_question (main, recipe-aoc, recipe-owner-admin) | PASS | fresh, be342b93 | Red on rc.50 and main: the steward seat was fenced ("owner-genie holds the seat") and the harness did not ask. Cause: 6ff6d72c (yoke 0cd6d220, read right after send). Confirmed fixed first on the yoke fix branch d64bcf5e. `gpt5.6-sol` is a fixture name for the gate's in-process model server; no live model is called. |
| starter-gate: dispatch_zero_model / start-cap | PASS | fresh, be342b93 | Same cause, 6ff6d72c. |
| starter-gate: visitor_triage_candidate (recipe-visitor-aoc) | PASS at 706ea021 (per the conductor's run); FAIL at be342b93 | fresh | Two pre-existing layers were hidden behind earlier failures on rc.49 and rc.50. (1) The test registered a relative `bashy` as the non-Go shaping gate; test defect 26dc9d08, fixed by be342b93. Bisect: same detail at 5ec8b72f^ with 0af4f700, so not the 9b3d9d30 owner-line work. (2) The site build check exits 126, "retained released control plane unavailable for this selected image" (shape_slot.go); product p0 d3e96886, fixed by 604e34c8 in 706ea021. Verifier evidence: /srv/s832-bis/diag. |
| starter-gate: visitor_resolved | known limit in rc.51 | n/a | Product gap a6a64fe1, release-next. |
| starter-gate: recipe-visitor-aoc-questions-off | PASS | fresh, be342b93 | |
| starter-gate negatives: start-cap, no-approval, no-owner-delegation, no-identity | PASS (each gate verdict FAIL confirmed as required) | fresh, be342b93 | On rc.50 and main these failed "for an unrelated reason", the 6ff6d72c fencing; no-approval on rc.50 also hit a sum.golang.org stream error at build (venue flake). |
| starter-gate answering-on (opt-in): harness_question_answering_on, answering-no-delegation | FAIL | fresh, be342b93 | Opt-in coverage outside the landing verdict (landing verdict PASS; overall FAIL only through this). harness_question_answering_on times out; answering-no-delegation reports "missing refusal and forwarding evidence". Also red on rc.50; never reached on rc.49. **Not classified in this pass.** |

rc.49 control: an assembled umbrella at the rc.49 pins with a real go.work (/srv/s832-ctl49). It never reaches these starter-gate rows: recipe-aoc stops at `request`, on the chat-read bug fixed in rc.50 (1fb761a2). The rows were therefore root-caused directly on main and the fix branches, not against rc.49.

Venue incidents:
- The WSL lane rebooted at 17:46 and killed one control run.
- After that, rootless podman needed `podman system migrate`.
- Another gate job shares /srv/s832-rc51 for its steps.out. It did not touch the lane's tree or log.

Nothing is accepted here.
