---
id: a9d2a7fc6bfd
kind: test
title: 'R2j: the gate rehearses the three-host run: three sandboxes, two accounts, one circle'
seq: 3682
status: wontfix
priority: p1
created: 2026-12-05T11:54:54.481526Z
sprint: 797
sprint_id: 455dfa19-e0e1-5945-8e7b-2457d28f106d
sprint_title: Shape button, decision page and Riverside Bikes live tests (moved out of Sprint 795)
closed: 2026-12-10T16:46:38.133677Z
---

The rehearsal for the real run (owner decision 2026-12-05: one real run, three hosts, director dispatching, answering off). A starter-gate container workflow `three-host`, built on R2i's `recipe` (rows as data, R3's pack files read in place, same judge/scrub/publish-scratch), with three sandboxes standing for the three hosts.

- Three containers, one seat each, each its own account scope, its own home volume (mounted by that container only) and its own steward registry (`BASHY_HOST_ID` fixed per container: the official base has no machine-id). Derived image = official base + recorded platform-git step, as the gate already does.
- Two fake owners on the fake hub (reuse the two-owner pattern of `tests/circle-chat-e2e`): account A for the owner and contractor seats, account B for the admin seat. Mutual membership made the way the real run makes it: A `bashy member add <B email> --circle <circle>`, B `bashy member invitations --json` then `bashy member accept <id>`.
- Circle storage: one throwaway bare Git store reachable from all three containers, shared with account B by the store's own access (in the real run: the private repository's collaborator access).
- Flow: admin (B) asks over circle chat -> contractor seat's director dispatches the gate's headless stand-in -> change -> owner's genie approves under the owner's delegation (A) -> admin loads the sheet -> pack judge (38 + 7) -> scrub -> publish-scratch. Every stage PASS by name.
- Evidence says, in words, which layer is faked (hub, owner authorize/seat confirmation, harness launch, store access) and that the real run is the first to exercise it.
- Stop and report by name if the product's cross-account membership path or cross-container dispatch does not work end to end: that is a finding for the owner, not something to work round.

Acceptance: `three-host` green in the container lane on the Linux gate host (manager runs it); existing workflows and `recipe-*` unchanged; launcher tests pass. No product change. Dev box: no agentos e2e tests except with HOME=$(mktemp -d) BASHY_HOME=$(mktemp -d).

## Dropped from Sprint 794, 2026-12-05 (owner decision via the director)

The real runs are dropped; the sandbox end-to-end tests suffice for the price
change. Not built in this sprint; its cross-host case moves to Sprint 795's
first story to decide.

## Reopened, 2026-12-05 (owner reversed the skip, via the director)

The real tests go ahead as planned; R2j is needed again as the rehearsal for
the three-host real test. Assigned after R2i's recipe rows are green.

## Moved to Sprint 795, 2026-12-05 (owner decision via the director)

Not built in Sprint 794. The three-sandbox, two-account rehearsal moves with the real-run work; it waits on todo f78d9c0c.
