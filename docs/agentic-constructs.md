# Agentic constructs: the common thread

Status: draft for owner review, 2026-11-30. A design note, not a plan. It
adds no story, starts no sprint and changes no acceptance. It names the
constructs the agentic era needs, the contract they share, and which
existing sprint owns each piece.

## 1. Thesis

Programming languages have followed the technology underneath them:

| Era | Layer | Language |
|---|---|---|
| hardware | the machine | assembly |
| firmware | the device | C |
| software | applications | C++ and its many descendants |
| shapeware | apps an agent builds and reshapes from a spec | Bash# |

Each language took over what the layer before it made the programmer spell
out: assembly the wiring, C the machine, C++ the organisation of large
programs. An agent takes over the procedure itself.

Bash# is the shapeware language, but its constructs are still software-age
ones. Command, conditional, loop and variable all spell out how. What is
left for a person to express in the agentic era is what is wanted, how to
judge it, and who may decide.

## 2. From passive to active

In every earlier era a program is inert text and control comes from outside:
something calls the function, runs the script, drives the loop. An agentic
construct is not an object waiting for an outside agent to invoke it. It has
four properties a passive construct lacks:

1. **It starts itself.** It responds to a change in the world, not to a call.
2. **It persists.** It holds until its judgement is satisfied, and acts again
   when that stops being true.
3. **It decides.** It chooses how, inside its authority, and asks when the
   decision is not its own.
4. **It learns.** What it decided, and what it was told when it asked, becomes
   part of it.

Today's `agentic function` is the passive form: it can only be called from
inside an `agentic { }` scope, and the interpreter never calls a model.

## 3. The constructs

| Was | Becomes | Built on | Owner |
|---|---|---|---|
| command | a goal with a done-check | `bashy autopilot run` | Sprint 762 D8 |
| conditional | a typed decision that returns an enum member | the typed-decision stage, enums and the exhaustive `switch` | nanopipe Sprint 759, Sprint 760 N3 |
| loop | work until the done-check passes, inside an envelope | autopilot | Sprint 762 D8 |
| variable | context and memory, including what an outpost has observed of its surroundings | the kb, ambience facts | Sprint 760 N6 |
| function and command lookup | a skill found by meaning, with a typed signature | the skill selector and converter | nanopipe Sprint 761 K2, K3, K5 |
| (no ancestor) | level, envelope and safe stop | `@autopilot`, the autonomy dial | Sprint 762 D5 to D7 |
| (no ancestor) | ask | exit status 6, approval requests | Sprint 762 D1 to D3 |

Two supporting pieces sit under the table. Sprint 760 N5 and N7 record
decisions and gate, promote and roll back the models that make them. Sprint
763 repairs the typed core the constructs return values through: in mixed
mode a typed expression can today succeed with source text or a wrong number.

## 4. Admissibility test

Go constructs entered Bash# through a short test, a start-site table and a
published delta table with one fixture per row
(`bashsharp/docs/bashsharp-ergonomics-tier.md`, `bashsharp/docs/go-delta.md`).
The same method applies here. A construct is admitted only if all five hold:

1. **It has a start shape stock Bash rejects**, so adding it breaks no script.
2. **It lowers to shipped mechanisms**: guard, confirm, approval, autopilot,
   the model routes. No new runtime machinery per construct.
3. **It is inert** with the dialect off and under `--posix`.
4. **It is bounded.** It carries an envelope and ends in a recorded outcome or
   a safe stop.
5. **It degrades.** With no model available and the level at `observe`, it
   still runs and falls through to asking.

## 5. The shared contract

This is the part no sprint owns today. Each rule is stated once so the
sprints build to the same thing.

- **Types.** A choice question returns an enum member, a yes/no question a
  boolean, a score an ordered level. The exhaustive `switch` then forces the
  program to handle every outcome.
- **Exit status.** Yes and no map to 0 and 1. "Unsure" maps to the existing
  status 6 (yield), so `if bashy decide …; then` needs no new grammar.
- **One rule for "unsure".** A recorded rule first, then the local model, then
  an agent, then a person, whose answer is offered back as a rule. This is
  the who-to-ask order of Sprint 762 D1; decision points do not each invent
  their own fallback.
- **Guards win.** A decision chooses among actions inside the envelope. It
  never widens it.
- **Skill signature.** A skill declares typed inputs, a typed result and its
  `@require`, `@ensure` and `@guard`. That makes it an expression the language
  can compose and check, not only a command.
- **Skill resolution order.** The outpost's own variant, then the shared
  skill, then a newly generated one. This is the agentic counterpart of
  `PATH`.
- **Record and replay.** Every decision is a span carrying the question, the
  options, the choice, the confidence and the version of the model or rule
  that decided. A run can be replayed from its recorded decisions, so a
  script that uses a decision can be tested.
- **Rollback.** Promotion and rollback apply to skill variants as they do to
  models.

## 6. The human reference model

A person at work already answers the questions active constructs raise.

| Question | How people handle it |
|---|---|
| Lifetime | Nobody terminates. People hold many goals, rank them, park some and drop the ones that stop mattering. |
| Soundness | Nobody proves in advance what a person will do. People are bounded by role, law and accountability, and trusted in proportion to their record. |
| Conflict | Negotiation first; then whoever sits above both parties decides. |
| Accounting | A budget, with someone answerable for the spend. |

Agency is nested: a person, in a team, in an organisation. So constructs
nest, and a conflict between two is settled by the one that encloses them.

An agent that is to be better than a person should be better exactly where
people are weak: memory across handoffs, a record of its reasons made as it
works, a judgement that is a check that ran, trying several approaches at
once, and a budget held exactly.

One thing does not transfer. People earn latitude slowly and carry the
consequences of their mistakes. An agent has no such stake, so its autonomy
is granted from evidence, set by the owner, and revocable. This is why level
and envelope are constructs and not policy added afterwards.

## 7. Sequencing

- nanopipe Sprint 759 D3 (the evaluation report) comes before Sprint 760 N3.
  Without it there is no measured accuracy for the decision construct.
- Sprint 763 S1 and S2 come before nanopipe Sprint 761 K2. K2 accepts a
  conversion when `bashy --bashsharp --check` passes, and the same checks are
  the training reward for K5; today that check passes scripts with type
  errors.
- The contract in section 5 comes before any construct syntax.

## 8. Open questions for the owner

1. The README says the interpreter never calls a model. An active construct
   changes that. Lowering to a model route keeps the interpreter itself
   model-free; the claim needs rewording either way.
2. Where does the confidence threshold live: on each construct, in the
   envelope, or globally?
3. What do "run" and "stop" mean for a program of live constructs that does
   not terminate?
4. Who arbitrates when two goals disagree and no construct encloses both?
5. How are the constructs measured? The agent experiment in
   `bashsharp/docs/claims.md` had the guard and fence arms far below plain
   Bash, traced to configuration. A construct can make agents worse until
   shown otherwise.

## 9. Direction: the constructs as the core

Owner note, 2026-11-30: the agentic constructs could be the core, and every
command and tool supported today, the yoke commands included, could be
written on the fly in the form of tools, skills and the like.

This inverts today's arrangement. Now the commands are the core and the
agentic parts are annotations around them. In this direction the core is the
constructs plus a small fixed base, and a command is something a construct
produces when it is needed: generated, checked, then kept.

What already points this way: `bashy commands add` and `bashy shape` (a
missing command is registered, an ill-fitting one is shaped), skill-scripts,
the converter of nanopipe Sprint 761 K5, per-outpost skill variants (Sprint
760 N6), and the util and tool split of Sprint 746, where everything outside
the invariant utilities is already a tool.

Conditions this direction has to meet (the author's reading, for review):

- **A fixed base remains.** The Bash 5.3 engine and the POSIX utilities are
  certified as fixed artifacts and are not generated. Where the line between
  the base and the generated part sits is an open question.
- **Generated once, then pinned.** A command written on the fly is accepted
  by program checks, cached and versioned. It is not rewritten on each call,
  or the same script would mean different things on different runs.
- **The checks have to be sound first.** A generated command is only as
  trustworthy as the gate that accepts it (Sprint 763).
- **The generator needs tools itself.** Whatever writes commands runs on
  something; that something is part of the fixed base.

## 10. Not in scope

Grammar or syntax for any construct, implementation, new stories, and any
change to a story's acceptance.
