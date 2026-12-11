---
id: 8cad8f7e7efe
kind: test
title: 'All six shipped starters pass the designed path on the release candidate: start, create, shape, share, today (one evidence record, a named row per starter per step)'
seq: 4057
status: done
priority: p0
labels:
    - shaping
    - release
    - starters
created: 2026-12-11T06:08:12.496567Z
assignee: claude-fable5.2-s837
sprint: 837
sprint_id: f5467ac6-d791-57fd-bfcf-f2cd3bff78f5
sprint_title: 'Every shipped starter works as designed and advertised: start, create, shape, share, today (six starters, one evidence record)'
closed: 2026-12-11T11:09:54.81599Z
closed_by: claude-fable5.2-s837
---

Owner request 2026-12-10: a bashy user who starts a shipped starter must not find it broken. Today the six starters (today, artisan, professional, storefront, household, club) work as apps, but the whole designed path is proven for none of them on the current candidate: hosted-starters-e2e covers only club and professional (Sprint 824 candidate), and the Riverside Bikes starter gate is red past the visitor row.

## Designed path, per starter

On the release candidate as shipped (no replaces, no test-only wrappers), from a fresh install, by CLI and by the same verbs over MCP:

1. Start: the starter's own verb runs it from the shipped binary; its conform contract passes.
2. Create: a new app is made from the starter (`bashy <starter> source DIR`, registered as a shaped app) and passes the same contract.
3. Shape: wish, verify, preview, approve; the change is live; undo restores the previous version.
4. Share: the owner admits a member (`bashy share add`); the member, on another vendor's agent stub, uses the app and files a wish; the owner approves it; a non-member is refused.
5. Today: the person's side of the app shows in `bashy today`.

## Acceptance

- One evidence record on the gate host for one frozen candidate: a row per starter per step above, six starters, each row PASS by name. Fakes for accounts and model calls; finishes in minutes; never on a dev box.
- Reuse the existing runners: extend tests/hosted-starters-e2e from two starters to six and add the create/undo steps; keep tests/starter-gate-e2e for the unattended visitor-to-live loop on Riverside Bikes, green on its main rows with the sh wrapper in visitor_test.go removed.
- Every red row gets a root cause recorded (product, test or venue) before any fix; no skip, quarantine or re-baseline.
- The release notes of the candidate name any starter step that is still red as a known limit. No starter step is reported as working without its row.

## Blockers (stories on this sprint unless noted)

- d98c51b2 (p0): shape verify cannot run a build that is a bashy script; every starter except today builds through one.
- a6a64fe1: shape approve cannot activate the first shaped candidate of an app with no installed release.
- d35e0de8 (p0, not linked): the console cannot build a desk example app as a shaped member instance; check whether the share step hits it for a starter and link it if so.
- 1193462a (p2): shape wish --agent fails in the delegate (go.mod not found).
- 72b4df94, db0e4553: storefront and artisan starter shipping todos still open; confirm shipped or finish.
- b0e7c781 (S7, on Sprint 832): harness_question, owner_approval and dispatch_zero_model were red on rc.50 and unclassified; rerun with a valid control.

## Non-goals

No new starter, no new feature, no new verifier. Real accounts and live-site checks are release-train items, not this story.
