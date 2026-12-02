---
id: 01a2384f-067f-7737-a9d2-15befed14b6f
seq: 36
form: page
type: runbook
title: 'Pre-validation checklist: prevent non-defect reds before release gates and integrations'
description: 'WHEN you are about to run release gates, a measured dist, QA, or integrate worker branches across repos: check the venue (disk, load, lease, QA hosts), repository hygiene (producer pins, generated copies, provenance, conflict markers), integration traps (stale workspaces, merge commits dropped by rebase) and operator flags first; 17 of 25 reds in one release session were preventable this way'
tags:
    - release
    - integration
    - checklist
    - gates
    - venue
status: candidate
evidence: 'session 2026-12-02 (rc.43/rc.44, cloudbox v0.18.87, Sprint 767): 25 reds classified'
source:
    tool: claude
created: "2026-12-02T19:50:32Z"
---

Most reds in a release or a multi-repo integration are not product defects. One session (2026-12-02: bashy rc.43/rc.44, cloudbox v0.18.87, Sprint 767) had 25 reds: 8 product defects and 17 that a check before the run would have prevented or explained (venue, hygiene, operator and integration errors). Run this list BEFORE spending a gate run. Automate every item marked [auto]; the rest are judgment.

## 1. Venue (the machine the gates run on)

- [auto] **Disk**: free space covers the run plus the largest artifact (dist ~25-30 GB). Stale lane outputs and temp dirs fill shared disks between runs; check right before, not once per day.
- [auto] **Load / quiet window**: timed gates (dist budget, PTY and cancellation deadlines) fail under other agents' load. Measure load; for a timed gate take an exclusive lane and announce a quiet window first.
- [auto] **Lease alive**: renew the lane claim on a heartbeat for the whole window; a lapsed claim lets another agent into the lane mid-run.
- [auto] **QA hosts reachable**: every release-host role answers (ssh/mDNS) before dispatch; decide a substitute up front if one is offline and record the substitution.
- **Clean-machine QA**: run install checks on a clean PATH AND with an older version first on PATH. An older binary on PATH can mask a broken first-run path for several releases.

## 2. Repository hygiene (multi-module, producer/consumer)

- [auto] **Producer before consumer**: a consumer commit that uses a new producer API lands with the pin move, never before. Verify with a standalone build (GOWORK=off / no workspace file) of the touched packages: a workspace build hides a missing pin.
- [auto] **The whole pin move**: every module that pins the producer (root and nested go.mod/go.sum), sibling repos that must agree (sibling-pin test), replace lines, and any hard-coded source pin (source-mount table). Run the pin-agreement tests before pushing.
- [auto] **Generated copies current**: re-run the generators (embedded adapter copies, `go generate`) and require a clean diff.
- [auto] **Candidate provenance**: the approved commit is reachable from the default branch if the gate requires it; build release candidates where the harness looks for them.
- [auto] **No conflict markers / valid frontmatter**: after applying any patch or 3-way merge, grep for `<<<<<<<`/`>>>>>>>` and parse YAML frontmatter before committing; quote YAML values that contain `:` or `'`.

## 3. Integration of worker branches

- **Workers start stale**: a workspace cloned from a shared checkout can be far behind origin and its siblings at old pins. Give rulings where the worker reads them regardless of git (sprint directives), and have workers refresh siblings from public URLs.
- [auto] **Check for merge commits before rebasing**: `git log --merges BASE..BRANCH`. Rebase drops merge commits silently (and whatever they carried). If the base is already an ancestor, fast-forward instead.
- **Apply diffs, never copy files** from a stale checkout onto origin; merge story status field by field.

## 4. Operator invocation

- Read the exact flags from the last green record before invoking a gate (role, prepare mode); paste the command, do not retype it.
- Prepare the full worktree the scenario needs (nested source checkouts) and verify it before starting.
- Cleanup: inspect a directory before proposing it for deletion (`du -sh */*`), name its real contents, prefer the tool's own prune verb, and never use a prune that also removes shared caches.

## 5. When a red still happens

Root cause before any fix: name the failure, check the venue at the same commit, bisect, classify (product, test, venue, process) and record it. Keep the full output of every run (do not tail it away): an unreproducible failure with lost output cannot be classified.
