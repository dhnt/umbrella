---
id: 67e5320e05c0
kind: feature
title: 'R3: Real lane recipe: three seats, minimum bands, action record'
seq: 3628
status: wontfix
priority: p1
labels:
    - showcase
created: 2026-12-05T01:47:50.480414Z
assignee: codex-gpt6-astra
sprint: 797
sprint_id: 455dfa19-e0e1-5945-8e7b-2457d28f106d
sprint_title: Shape button, decision page and Riverside Bikes live tests (moved out of Sprint 795)
closed: 2026-12-10T16:46:33.167626Z
---

Read docs/sprint-794-master-execution-plan.md first, starting with its last section, 'State and handoff'. Where an older section of the plan differs from this story, this story holds.

The real lane recipe, as the thin agent-bench pack plus a seats file. It reuses the agent-bench runner, isolation and scoring (worst of K runs against the pass line) and builds no runner of its own.

- The recipe starts three directors (R6), one per seat, each with its own bashy home; the directors start the harnesses. Nobody starts a harness by hand.
- The seats file is data: per seat, the director's model and the harness and its model. Rows: owner muse, admin the OpenAI agent, contractor claude; and the showcase video's mapping. One harness with three models, or one agent in every seat, are further rows.
- Before a run, each binding's band is checked against the seat's minimum from the specs and refused by name, with the fix, when it is lower. Nothing enforces a strict minimum today.
- Every result row records, per seat, the director's model, the harness, the model and its band; the specs' version; the bashy version; the stack; and step times, from which the headline number is read: from the admin's request to the changed page being live. Also the time to the first working app and the count of turns and approvals.
- The action record (each seat's bashy commands and the messages exchanged) is written and then scrubbed before it can be published: tokens, credentials, home paths, host names. The scrub fails closed.

Acceptance: a dry run with the agent-bench stand-in agent passes; a binding below the minimum band is refused by name; the scrub step has a test with planted secrets. Depends on R1, R6 and Sprint 791.

## Muse seat, 2026-12-04

From the review against Sprint 786 (plan, last section): (1) wire each seat's harness to the seat's bashy home with `bashy install-agent` and nothing by hand; the harness keeps its own sign-in; do not edit the installer's tables, a needed change goes through Sprint 787 G0. (2) bashy starts a headless harness with no approval and no sandbox, so state in the recipe where each seat runs and what it can touch; the owner seat matters most. (3) For the muse seat the dry run can use Muse's own offline provider with the real executable. (4) Muse is verified on macOS only; another run host depends on Sprint 786 M1.

## Admin files and the store, 2026-12-04

Owner details, 2026-12-04 (plan, last section): the recipe places the email request and the price sheet fixtures in the admin seat's home. The circle's store for the real run is as the owner decides at R0; the recommendation is a private repository created with the shipped tool, an empty store per run, and no seat holding write access to the public repository that holds the specs and the contract. The conversation is published only as a scrubbed copy.

## Request and price sheet in the repository, 2026-12-04

Owner, 2026-12-04: the recipe places no request or price sheet in a seat's home. They are files in the one repository and each seat works from its clone.

## Private store, 2026-12-04

Owner, 2026-12-04: the store is the private repository dhnt/riverside-bikes-store (exists, README only). Set it as the demo circle's storage with `bashy profile storage set`, as a person would. A fresh branch of it per run gives each run an empty store; no per-run repositories and no cleanup job. The seats use the credentials already on the run host and get no write access to the public repository. Owner's ask for every design choice here: KISS and MVP.

## Manager, 2026-12-04: the agent-bench pack moves here from R1

R1 closed without its last bullet: the thin agent-bench pack that points at
the specs at a pinned commit is built here, with the seats file. Pin spec
v0.2, dhnt/riverside-bikes 651697c (owner GO 2026-12-04); per the director,
the real lane starts from the reference build `runs/reference` (02038bc) and
measures the admin's price-import change, request to live page. A spec change
is a new version: rebuild the reference and rerun the contract first.

## Director, 2026-12-04: the answer key

The gate lane's stand-in patch for the price import lives in bashy
(`tests/starter-gate-e2e/starters/riverside-bikes/`), never in
dhnt/riverside-bikes. It is the answer key to the task the real lane
measures: a seat that fetches or reads it fails the run, and the scrubbed
action record must show any such access. The recipe gives seats only a clone
of dhnt/riverside-bikes; nothing from bashy's tests directory.

## Director, 2026-12-04 (23:55 PST): answering ships off

The seat director lands with dispatch on and answering OFF (answering is a
separate switch, off by default, until an independent read returns safe for
it). So in the real run a harness that asks a question is not answered by its
director: the question climbs. The recipe states this, and each seat's
instruction tells its harness to proceed on its best reading and record the
assumption rather than stop to ask. A run that stalls on a question is
classified "needs director answering": evidence, not a failure of the agents.

## Manager brief, 2026-12-05 (03:45 PST): KISS shape and the rehearsal

Build R3 as data on the existing agent-bench runner, not a new program:

- A new pack `agent-bench/packs/riverside-bikes/` driven by the runner that
  exists (`bashy dag bench` / `bashy dag dry` in agent-bench `DAG.md`, K runs,
  `results.jsonl`, the benchbot stand-in). New glue is Bash# (dag steps or a
  skill-script); no new Python, no new Go program unless a step cannot be
  done with shipped bashy verbs.
- `seats.yaml` (data): per seat (owner, admin, contractor) the director's
  model, the harness and its model, the seat's minimum band (L3). Rows: the
  real three (muse / OpenAI agent / claude) and `rehearsal` (stand-in harness
  in every seat, controlled model). A binding below the seat's minimum is
  refused by name with the fix, before anything starts.
- Per seat: its own bashy home and account scope; the seat's steward and its
  director started with shipped verbs (dispatch on, answering OFF, as landed
  in bashy bb627c8a); harness wired with `bashy install-agent`. Seats get only
  a clone of dhnt/riverside-bikes at spec v0.3 (7d95edc) from runs/reference
  (02038bc); nothing from bashy's tests directory (answer key).
- The run: the admin's request (scenario/admin/request.txt) -> contractor's
  director dispatches -> owner's approval through the owner seat's genie under
  the owner's delegation -> admin loads the sheet -> conform judge on the
  contract incl. CONTRACT.price-import.md -> result row (what ran, bands,
  versions, step times, request-to-live) -> action record scrubbed fail-closed
  (test with planted secrets) -> publish (a `PUBLISH=scratch` mode writes to a
  scratch directory/branch; only the real run publishes to dhnt/riverside-bikes).
- Rehearsal = acceptance: the `rehearsal` seats row run end to end inside a
  sandbox (`bashy oci`, official base image + the recorded platform git step,
  as the starter gate does) on the gate host, fake owner/admin/contractor, a
  throwaway local Git store as circle storage, PUBLISH=scratch. Green = every
  stage PASS by name, evidence saved. Same runner, seats file, request,
  approval step, judge and publish step as the real run.
- Never run a test-built bashy with the dev box account home (todo 4d45f9f5);
  candidate builds run only in the sandbox with their own HOME/BASHY_HOME.
- Out of scope here: the three-sandbox cross-host rehearsal for R4b (filed
  separately as a starter-gate workflow).

## Manager answers to the worker, 2026-12-05 (03:40 PST)

1. No gate host for the worker: the manager runs the rehearsal there.
   Deliver a `rehearse` dag target that runs inside `bashy oci` (official
   base `localhost/bashy-base:v1.0.0-rc.40` plus the platform git step, as
   `bashy/tests/starter-gate-e2e/container/main.go` does), and unit tests:
   seats preflight refusal by name, scrub with planted secrets, `dag validate`.
   Nothing heavy on the dev box.
2. Seats are not launched by the bench runner's interactive agent start: in
   this pack the directors start the harnesses. Per-run steps are shipped
   bashy verbs: per-seat HOME and account, circle and store, steward plus
   `bashy meet director` (dispatch on, answering off), the admin's request
   over circle chat, approval by the owner seat's genie under the owner's
   delegation, the conform judge. Reuse the runner only for K, results.jsonl
   and scoring.
3. Port, do not reinvent: the gate's Go helpers wrap CLI verbs. Read
   `bashy/tests/starter-gate-e2e/setup_test.go`, `steward_test.go` and
   `approval_test.go` for the verb sequence. Fake accounts = per-seat HOME
   plus `bashy agent add`; stand-in harness = `bashy tools set <tool> --set
   cli.binary=<path>` pointing at the gate's stand-in harness built from
   `tests/starter-gate-e2e/harness`, given by path in the seats `rehearsal`
   row; controlled model = an OpenAI-compatible stub URL in that row. Never
   copy `starters/riverside-bikes` (the answer key) into the pack.
4. A seam with no shipped verb: stop at that step, commit what works, list
   the gap by name with the verb it needs. No workaround.
5. Dev box rule until todo 4d45f9f5 lands: no `go test` of
   `bashy/internal/agentos` e2e tests unless prefixed with
   `HOME=$(mktemp -d) BASHY_HOME=$(mktemp -d)`; never run a test-built bashy
   with the real home.

## Worker handoff, 2026-12-05: partial delivery, workflow NOT_RUN

Agent-bench `663910d` adds `packs/riverside-bikes/`: pinned spec v0.3.0 and
reference identities, real/video/rehearsal seats data, read-only band preflight,
fail-closed private-action scrub, negative tests, recipe and callable DAG steps.
The preflight reads both director and harness bands from the model catalog and
checks the pinned spec's L3 floors. The scrub preserves answer-key evidence,
refuses residual secrets or incomplete inventories and creates no output on
failure. No second runner, installer-table edit or new Python/Go program.

Verified on installed bashy `bb627c8`: pack DAG `check` passes ten named checks,
including low director and low harness refusals by name with fixes, planted
secrets, residual secrets, malformed input and evidence-erasure negatives.
Pack DAG `rehearse` exits 1 with the missing stages named. No candidate binary
ran against a developer account home. Root bench/dry, three-seat workflow,
contract judge, measured results and full publication remain **NOT_RUN**.

Manager messages 17349 and 17351 instructed the worker to stop at missing
shipped verbs, commit these pieces and not build workarounds. Three seams:

- Fake hub/owners are created with `cloudboxfake.New/AddOwner/SeedProfile`
  inside the starter gate's Go tests; no fixture-service verb was found.
- The gate injects the verified fake owner through the `seat-host` test
  executable. Shipped `steward authorize` intentionally has no unattended
  bypass; its fixed single-account helper is not three independent seats.
- Benchbot consumes interactive stdin and applies a reference overlay; no
  director-compatible headless/install-agent stand-in path is shipped.

The root runner also directly starts `chat -i`; it needs a director workflow
hook while retaining its existing K, isolation and scoring. The manager is
taking the fixture seams to the director; the likely next venue is a
starter-gate container workflow consuming these pack steps. `request`, `judge`,
`scrub` and scrubbed-action `publish-scratch` are individually callable in the
pack DAG; they do not claim the incomplete end-to-end workflow has passed.

## Moved to Sprint 795, 2026-12-05 (owner decision via the director)

Not done in Sprint 794: the real runs were stopped by the owner (2026-12-05, about 09:50 PST). A business owner or admin must not be expected to type a terminal command, and the delegation and seat confirmations are terminal-only today. Real-test tries stayed 0/3 and 0/3. Waits on todo f78d9c0c (signed-in decision page) and todo 35320d70 (shipped shape CLI path for a cli app). Baselines stay published: v1.1.0 price import 64 s, v1.2.0 Saturday 89 s.
