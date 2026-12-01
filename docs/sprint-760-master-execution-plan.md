# Sprint 760 plan: bashy x nanopipe

Status: backlog, planning only (filed 2026-11-29). Owner review before any story starts.

## Descoped 2026-11-30 (owner): only what Sprint 762 needs

Sprint 762 (agent self-decision-making and autonomy) asks a recorded rule first, then a local model, then an
agent, then a person. This sprint now supplies only the local-model step and what keeps it trained.

| ID | State | Why |
|---|---|---|
| N3 | Kept, MVP | The one decision route, `bashy decide`, and an MVP story for a single decision point. The inventory is Sprint 762 D4's, not redone here. |
| N5 | Kept, MVP | The record is Sprint 762 D2's. This adds only what training needs (model or rule version, replay, a person's answer as a labelled row) and the opt-in export. |
| N7 | Kept, MVP | The decider only, on N3's one decision point: refit, gate, promote, roll back. No GPU. |
| N1 | Off the sprint | A GPU job verb; Sprint 762 does not use one. |
| N2 | Off the sprint | A bug in the built-in git. |
| N4 | Off the sprint | A go or no-go on a local domain model route. |
| N6 | Off the sprint | The outpost ambience loop; Sprint 762 does not depend on it. |

The four stories taken off are not cancelled. They stay open with no sprint. Order of the three kept: N5 with or
after Sprint 762 D2; N3 after the nanopipe Sprint 759 report and an owner go; N7 after N3 and N5. The sections
below are the original plan, kept for the record.

## Context

nanopipe (github.com/dhnt/nanopipe) is a small LLM training pipeline written in Bash# on bashy. Running it
showed three things bashy can offer every user:

1. **Run-anywhere GPU jobs.** nanopipe's cloud runner and host runner solve problems any bashy user with a GPU
   job meets:
   - one claimed machine;
   - a hard spend stop, checked every few minutes, plus a budget alarm set before launch;
   - an instance that shuts itself down at its own deadline, so the stop does not depend on the controller;
   - artifact sync at least every 30 minutes;
   - build and model caches kept in the private object store;
   - a retry across zones when capacity is short.
2. **Fast, calibrated, local decisions.** nanopipe's Sprint 759 trains a typed-decision model (choice, score,
   yes/no probabilities in one forward pass). bashy makes many small decisions of exactly that shape.
3. **A local bash and Bash# aware model**, from nanopipe's release stage, as a `bashy model` route.

It also met a bashy gap on the way: the built-in `git` has no shallow fetch (`git fetch --depth 1` says
"unknown flag: --depth"). The nanopipe runner works around it with `git --external=true`.

## Stories

| ID | Title | Kind | Depends on | Acceptance (summary) |
|---|---|---|---|---|
| N1 | `bashy gpu run`: run-anywhere GPU job verb | feature | - | A default Bash# custom command (bootstrap-registered, no core Go). Venues: `aws` (one tagged instance, spend stop, budget alarm, self-terminating deadline, sync, caches, zone retry) and `host` (claim a fleet host, run, release). The job is a script plus its env; the verb never knows what the job is. `--dry-run` proves the launch with no spend. Tests run against a fake cloud CLI on PATH, no network, no spend. nanopipe's runner is the first client: its pass-1 run moves to the verb with no behaviour change |
| N2 | Built-in git: shallow fetch | bug | - | `git fetch --depth N <remote> <rev>` works in bashy's built-in git, or fails with a message that names `git --external=true`. Regression test. Root cause recorded first |
| N3 | Decision points: typed local decisions in bashy | spike | Sprint 759 report, owner go | List bashy's decision points that fit a typed decision: hint shown or not, destructive or not, todo kind and priority, message routing, vendor switch after a quota error. For each, give the current rule, the question type, the label source, and what happens below the confidence threshold (fall back to the current rule or escalate). Design one route interface (`bashy decide`), a local decider by default, any provider by choice. Guards stay authoritative, with an explicit, logged override. Output: a design note and a filed MVP story for one decision point |
| N4 | Local domain model route | spike | nanopipe pass-1 report, owner go | From pass-1's domain scores (bash, Bash#, todo), decide whether nanopipe's release GGUF is worth registering as a `bashy model` route for check-fix suggestions, command explanations or bash/PowerShell rendering. Recorded go or no-go with the numbers |
| N5 | Opt-in usage data for training | spike | N3 | A design for an opt-in, local-only export of labelled outcomes bashy already sees: hint followed, guard override, sandbox pass or fail, conform verdict, final todo triage. Scrubbed (no paths, hosts, names, secrets), never sent anywhere by default, the user can read every row before sharing. Output: a design note and the schema |

## Order

- N1 and N2 can start after review; they need no new evidence.
- N3 waits for the Sprint 759 report.
- N4 waits for the pass-1 report.
- N5 follows N3.

## Not in MVP

- Replacing conform's deterministic judge with a model. A model may at most rank candidate fixes.
- Large chat or agent models trained here; those stay on vendor routes and the sphere.
- Multi-GPU or multi-node training jobs.
- Spot instances.
