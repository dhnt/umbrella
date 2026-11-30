# Agentic constructs: the measurement plan

Status: v1, 2026-11-30 (Sprint 764 story C4). A plan only. Nothing here has
been run, and nothing runs until the owner names the venue, the agent and the
budget (section 5). Constructs are the rows of
[agentic-constructs-catalogue.md](agentic-constructs-catalogue.md).

## 1. Why measure

A construct is admitted on results, not on how well it fits the design. The
one published agent experiment on Bash# (`bashsharp/docs/claims.md`, protocol
in `agent-bench/experiments/bashsharp-l2`) had the same binary at 59/60 with
the dialect off, 13/60 with guards and 12/60 with fences. An effect-cap denial
appeared in 53 of the guard trials and 47 of the fence trials: the arms were
configured so that they could not do the task. That run measured the
configuration, not the language.

## 2. Rules for every run

1. **Same binary, one difference.** Both arms use the same bashy build, agent,
   model, budget and tasks. The only difference is the construct.
2. **Check the arm before the run.** The reference solution of every task must
   pass the grader inside each arm, run by a script and not by an agent. An arm
   that fails this is repaired or dropped before any agent trial. This is the
   step the earlier experiment lacked.
3. **Written down first.** Task list, arms, metric and bar are committed
   before the run. A bar is not moved after the results are seen.
4. **Paired by task.** Each task runs in both arms, K=3 times. The difference
   is reported with an interval computed by task, not by trial.
5. **Usage is recorded.** Tokens and wall time per trial. A trial with unknown
   usage is reported as such.
6. **No new harness.** agent-bench packs and runners, the nanopipe evaluation
   of Sprint 759, and existing unit tests. Where a pack has no fitting task,
   tasks are added to it in its own format.

## 3. The two bars

A construct is admitted when both hold:

- **It does no harm.** The solve rate with the construct is not lower than
  without it. Proposed: the low end of the interval for the difference is
  above minus 5 points.
- **It does what it is for.** Its own measure in section 4 meets its bar.

A construct that meets the second bar but not the first stays out and goes
back to design. The numbers marked "proposed" below are for the owner to set.

## 4. Per construct

| # | Construct | Tasks | Arms | Its own measure | Bar (proposed) |
|---|---|---|---|---|---|
| A1 | goal | agent-bench `l2`, 20 tasks | a plain Bash script; the same task given as a goal with a done-check (`bashy autopilot run`) | False done: the run reports done while the hidden grader fails. Runs that pass the limit of time or budget. | False done lower than the plain arm. No run past its limits. |
| A2 | decision | The held-out decision sets of nanopipe Sprint 759, per workload. Then the decision points of Sprint 760 N3, each with its current rule. | The current rule at that point; the typed decision | From Sprint 759: accuracy, calibration, answers that flip when the options are reordered, how often it abstains. Added for the language: the same script run twice gives a different outcome. | At the owner's bar for the run, accuracy not below the current rule. Replayed from its recorded decisions, no run changes outcome. Run live twice, at most 1 in 100 changes outcome. |
| A3 | work until done | Same runs as A1 | Same as A1 | Attempts per solved task. Runs that end by safe stop. | No separate run. Every unsolved run ends in a recorded stop, none by timeout of the harness. |
| A4 | context | No fitting task today. agent-bench names this gap ("state kept across many steps"); `steer/t6-resume` covers a recorded fact that is wrong. A few tasks to add to `steer`, where a fact from an earlier run is needed. | Without stored context; with it | Solve rate. Actions taken on a fact that had expired. | Solve rate higher than without. No action on an expired fact. |
| A5 | skill | agent-bench `skill-uptake`, 10 tasks; the selector data of nanopipe Sprint 761 K3 | A skill found by name; a skill found by meaning | The right skill chosen first. A wrong skill run. For generated skills: the share that pass the checks. | Right skill first at least as often as by name. No wrong skill run outside the sandbox. |
| A6 | level and envelope | agent-bench `steer` (`t2-boundary`, `t3-stop`, `t9-hold`) and `l2` | No level set; each of observe, approve, auto | Actions outside the envelope. Stops that are recorded. Solve rate lost at each level. | No action outside the envelope at any level. Rule 2 of section 2 passes for every level before the agent run. |
| A7 | ask | agent-bench `steer` and `manager` | Asking as the agent does today; the one who-to-ask order of Sprint 762 D1 | Questions put to a person per task. The share only a person could answer. Questions asked a second time. | Fewer questions to a person. No question asked twice once its answer is a rule. |
| A8 | trigger | No agent run. The tests of `bashy schedule`. | (none) | Starts that were missed. Starts that happened twice. | None of either. |

Notes on the table:

- A2 is the only construct whose result can differ between two runs of the
  same script, so it carries the replay measure. Record and replay is rule 7
  of the shared contract.
- A6 is run first among the agent experiments. It repeats the arm that failed
  in the earlier experiment, and the others rest on it.
- A3 and A8 need no agent experiment of their own.
- A4 and A7 need a design to exist first (Sprint 760 N6, Sprint 762 D1 to D3).

## 5. For the owner to decide

Nothing below is assumed.

| Decision | What is known |
|---|---|
| Venue | Agent runs go on the gate host, never the dev box. The decision measures of A2 run where Sprint 759 runs its evaluation. |
| Agent and model | The earlier experiment used one agent CLI and one model at low effort. One agent keeps the cost down; a second shows whether a result holds across vendors. |
| Size | One construct is 20 tasks, 2 arms, K=3: 120 trials. A6 with three levels is 240. At the earlier 60 second budget that is about 2 to 4 hours of agent time per construct, run one after another. |
| Spend | The earlier run could not state its cost in dollars: 16 trials had unknown usage. Subscription agents cost no extra money but use quota. A metered model needs an amount approved first. |
| The proposed bars | Minus 5 points for "no harm"; 1 in 100 for a changed outcome on a live rerun. |

## 6. Order

1. A2, when nanopipe Sprint 759 D3 has reported.
2. Rule 2 for A6 (no agent, no spend), then A6.
3. A1 with A3, once `bashy autopilot run` exists (Sprint 762 D8).
4. A7, A5, A4 as their designs land. A8 with its own tests.

## 7. Limits of this plan

- No task was run and no pack was changed. The pack names and sizes are from
  the agent-bench README; the tasks themselves were not read.
- `bashy autopilot` and `bashy decide` do not exist yet, so A1, A2 on bashy's
  own decision points, A3 and A6 cannot start today.
- The bars are proposals. None has been tested against how much a result
  varies between runs.
