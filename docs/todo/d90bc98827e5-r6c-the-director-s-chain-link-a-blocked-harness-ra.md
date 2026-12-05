---
id: d90bc98827e5
kind: task
title: 'R6c: the director''s chain link (a blocked harness raises a request; the director answers or passes it up)'
seq: 3640
status: wontfix
priority: p1
created: 2026-12-05T04:08:35.118741Z
assignee: codex-gpt5.6-sol
sprint: 794
sprint_id: c6c603c6-6f3e-5660-9443-ccf80abfb72e
sprint_title: 'Riverside Bikes: shaping with three real agents from public specs, and a genie-driven workflow gate'
closed: 2026-12-05T11:18:00.930486Z
---

The chain-link half of R6 (55f6ace1ef7e); read that story and its 'Director's rulings' section. Sprint 791 K1 and K2 are on yoke main.

Base: yoke origin/main (a36a861b: R6 dispatch + R6b guards on top of K2 aa2f2766). bashy: branch origin/s794-r6-director (b3d43cb9), rebased first onto bashy origin/main (8e60671d); fix conflicts at the root. Build the pair with the workspace go.work.

Build:
1. A harness the steward started that is blocked raises a request with `bashy approve request`; per K2 a process with no role and no sprint lands on the steward link. Use `--from ROLE` explicitly wherever the caller's role is needed (K2 refuses to guess when one identity holds several roles).
2. The seat's director answers at the steward link within what `approve delegate` grants it: configuring a seat's director also records the delegation it needs (`approve delegate --to <director> [--kind ...]`), or the director verb names that exact command as the fix. Requests outside its delegation pass up the chain (assistant, then the person), unchanged.
3. Answering uses genie on the director's configured model; each model call increments model_calls in the director record. Dispatch stays model-free.
4. The answer reaches the harness: claude resumes headless (`--resume`); muse and codex start a fresh turn carrying the prior transcript and the answer (R6 recorded that they have no headless resume).
5. Errors name cause and fix; the director's tool list stays closed (answer_request, forward_request are already in it).

Tests: a stubbed harness raises a request; within delegation the director answers on a controlled model (in-process model server pattern of bashy internal/agentos/genie_apps_e2e_test.go) and model_calls is 1; outside delegation it is forwarded and the director makes no model call; a non-steward caller is refused by K2's rule. Commit in yoke (on a branch off main) and bashy (on s794-r6-director); do not push; do not touch umbrella pins or kb. Go only.

## Director, 2026-12-04: the default delegation

The seat's director (genie, holding the steward seat) answers only what its
delegation grants. Default, kept narrow: information requests and plain
decisions that carry no risk tag. Everything else (any risk tag, credentials,
money, release, deletion, person-only tags) passes up the chain unchanged.
State the default in the director verb's help and the kb page; test both
sides of it.
