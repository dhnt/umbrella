# Agentic constructs: the common thread

Status: v1, 2026-11-30. The owner ruled on the seven questions of Sprint 764
story C1 the same day; the rulings are in section 8. A design note, not a
plan. It adds no story and changes no acceptance. It names the constructs the
agentic era needs, the contract they share, and which existing sprint owns
each piece.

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
| variable | context and memory, including what an outpost has observed of its surroundings | the kb, ambience facts | N6 (todo 74e500777fa5, no sprint) |
| function and command lookup | a skill found by meaning, with a typed signature | the skill selector and converter | nanopipe Sprint 761 K6, K3 (K2 and K5 descoped, see section 7) |
| (no ancestor) | level, envelope and safe stop | `@autopilot`, the autonomy dial | Sprint 762 D5, D6 |
| (no ancestor) | ask | exit status 6, approval requests | Sprint 762 D1 to D3 |

The catalogue, one row per construct with its measured candidate shapes, is
[agentic-constructs-catalogue.md](agentic-constructs-catalogue.md) (Sprint 764
C2).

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

Changed 2026-11-30 (owner): nanopipe Sprint 761 was descoped. Converting
public skills with a model and training a converter on the result (K2, K5)
are won't do, so the second rule above has nothing to order for now. The
sprint instead runs public skills through the skill support bashy already
ships and files what is missing (K6). Two consequences: writing or adapting a
skill by a model has no owning story, and the typed skill signature of
section 5 has no story that produces it. N6 (todo 74e500777fa5, no sprint) names the converter
for adapting a skill; its rules-only first step does not need it.

Changed 2026-11-30 (owner): Sprint 760 was cut to what Sprint 762 needs. N3,
N5 and N7 stay, each as an MVP. N1, N2, N4 and N6 were taken off the sprint
and stay open with no sprint. So the context construct (N6) has a story but
no sprint.

Changed 2026-11-30 (owner): Sprint 762 was cut to an MVP of seven stories
(D1 to D6 and D8). D0 (the trace collector bug), D7 (the `@autopilot`
decorator) and D9 (autonomous shaping) were taken off and stay open with no
sprint. So the first form of level and envelope is the `bashy autopilot
level` verb, with no decorator and no grammar.

## 8. Rulings (owner, 2026-11-30)

Asked as a form (`s764-c1-rulings`), one choice and one comment box per
question. The owner picked the proposed option on all seven. The comments are
quoted as written; a reading marked "reading" is the conductor's, not the
owner's.

| # | Question | Ruling | Owner's comment |
|---|---|---|---|
| 1 | The promise that the interpreter never calls a model | Kept. A construct hands the work to a model route the owner has set up; the interpreter itself still never calls a model. | "bashy will have an embedded genie (agent) always active using local embedded models (e.g nanopipe/ollama)" |
| 2 | How sure the local model must be, and who sets the bar | The owner sets one bar per run, with the other limits; a construct inside may only make it stricter. | "this is the answers nanopipe should provide" |
| 3 | What run and stop mean | Every run ends: when its done-check passes, or its time or budget runs out. Long-lived work is started again by a schedule or a trigger. | "the nanopipe/jev should be designed to support this requirement" |
| 4 | Who settles two goals that disagree | Whoever is above both, in order: the program, the sprint manager, then the owner. | "nanopipe/jev could apply?" |
| 5 | What stays fixed if commands are written on the fly | The Bash engine, the POSIX utilities, the small core (model, tool, agent, commands, help, version) and the guard, approval and record machinery. Everything else may be generated. | "shapeware spec/versioning is the support." |
| 6 | The unit of agency | Nested, like people: a construct inside a program inside an organisation; each level can act, and the one outside holds the budget and settles disputes. | (none) |
| 7 | The eight shared rules of section 5 | Accepted as written. | "a nanopipe/jev enabled genie with software shaping/shapeware specs/versioning." |

What the comments add, taken together (reading):

- **The agent is inside bashy.** bashy carries an embedded genie that is
  always active and runs on local embedded models, trained by nanopipe and
  served locally. This is what makes a construct active without an outside
  agent invoking it. It is consistent with ruling 1: the genie is the model
  route the constructs hand work to; the interpreter stays model-free.
- **The decision model carries more than the conditional.** The typed-decision
  model (nanopipe Sprint 759, "jev") is expected to supply the confidence bar
  of ruling 2, to support the bounded run of ruling 3 (is the work done,
  continue or stop) and to settle the conflicts of ruling 4, each learned
  from the decisions people made first (see the clarification below).
- **Shapeware is how generated commands are kept.** A command written on the
  fly is held as a shapeware spec with a version (ruling 5). That is the
  "generated once, then pinned" condition of section 9, with the mechanism
  named.
- **The whole in one line** (comment 7): a genie enabled by the local
  decision model, with software shaping and versioned shapeware specs.

Clarification of rulings 2 and 4 (owner, 2026-11-30, after the form):

> "for both 2/4 nanopipe/jev should be trained/continuously and be used to
> make the decisions. starting with owner sets the bars, which will be the
> training data for future decisions. and use chain of commands and again
> this decision will be train data for nanopipe"

So both rulings describe where the decision starts, not where it stays:

- **Ruling 2, the bar.** At first the owner sets the bars. Each bar the owner
  sets is training data. The decision model is trained continuously on them
  and comes to make that decision itself.
- **Ruling 4, conflict.** At first a conflict goes up the chain of command.
  Each decision made there is training data. The decision model is trained
  continuously on them and comes to settle such conflicts itself.

The general rule this states: a decision a person makes today is the training
data for the model that makes it tomorrow. A person's answer is used twice,
once as the answer and once as a labelled example.

How this fits what is already planned (reading):

- Sprint 762 D3 turns a person's answer into a rule so it is not asked twice.
  This adds the second use: the same answer is also a training row.
- Sprint 760 N5 is where those rows are recorded (the decision, who or what
  decided, the outcome), and N7 is the loop that trains, gates, promotes and
  rolls back. A newly trained model takes over a decision only through that
  gate, and the previous one stays one step away.
- The rule that a decision never widens its limits still holds while the
  model takes over: it decides inside the envelope the owner set.

Still open:

1. How the constructs are measured. The plan is
   [agentic-constructs-measurement.md](agentic-constructs-measurement.md)
   (story C4). Nothing has been run: the venue, the agent, the size and the
   spend are the owner's to name, and the admission bars in it are proposals.

Settled since (owner, 2026-11-30, form `s764-c3-amendments`): once the model
has taken over a decision the owner used to make, the owner sees only the
decisions it was unsure of, plus a periodic summary.

The same form approved, as written, the paragraphs that carry section 5 into
the owning stories (Sprint 764 C3): Sprint 760 N3, N5, N6 and N7, Sprint 762
D5, and nanopipe Sprint 761 K2 (handed to that sprint's conductor).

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
the converter of nanopipe Sprint 761 K5, per-outpost skill variants (N6, todo 74e500777fa5), and the util and tool split of Sprint 746, where everything outside
the invariant utilities is already a tool.

Conditions this direction has to meet (the author's reading, for review):

- **A fixed base remains.** The Bash 5.3 engine and the POSIX utilities are
  certified as fixed artifacts and are not generated. The owner ruled where
  the line sits (section 8, ruling 5).
- **Generated once, then pinned.** A command written on the fly is accepted
  by program checks, cached and versioned, as a shapeware spec with a version
  (owner, ruling 5). It is not rewritten on each call,
  or the same script would mean different things on different runs.
- **The checks have to be sound first.** A generated command is only as
  trustworthy as the gate that accepts it (Sprint 763).
- **The generator needs tools itself.** Whatever writes commands runs on
  something; that something is part of the fixed base.

## 10. Not in scope

Grammar or syntax for any construct, implementation, new stories, and any
change to a story's acceptance.
