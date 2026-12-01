# Agentic constructs: the catalogue

Sprint 764 story C2, 2026-11-30. Design only. One row per construct of
[agentic-constructs.md](agentic-constructs.md), on the model of the Go delta
table. Shapes here are candidates: nothing is added to the committed
start-site table, and no parser, evaluator or runtime is changed.

## One source, two renderings

The source is `agentic-constructs-catalogue.tsv` (one row per construct) and
`agentic-constructs-shapes.tsv` (the measured candidate shapes). This page is
the rendering for people; every table below is produced from a source file by
the command shown above it, so the page cannot say something the source does
not. The rendering for tools is the same file as JSON:

    bashy lens -f tsv -t json docs/agentic-constructs-catalogue.tsv

## What each construct is

    cut -f1-4 docs/agentic-constructs-catalogue.tsv | bashy lens -f tsv -t md

| id | construct | replaces | says |
| --- | --- | --- | --- |
| A1 | goal | command | Get this outcome; this check says it is done. |
| A2 | decision | conditional | Judge this; the answer is one of a fixed set, or unsure. |
| A3 | work until done | loop | Keep working until this check passes, inside these limits. |
| A4 | context | variable | What may be drawn on, and what has been learned here. |
| A5 | skill | function and command lookup | Do this task; find the capability, or write it. |
| A6 | level and envelope | (no ancestor) | This much may be done without asking, inside these limits. |
| A7 | ask | (no ancestor) | This is not mine to decide; here is the question in your terms. |
| A8 | trigger | (no ancestor in the language; cron and event handlers sit outside it) | When this happens, take this up again. |

## Active behaviour

What makes each one more than an object waiting to be invoked: what starts
it, when it is done, what it decides alone, what it keeps.

    cut -f1,2,5-8 docs/agentic-constructs-catalogue.tsv | bashy lens -f tsv -t md

| id | construct | starts | done | decides_alone | keeps |
| --- | --- | --- | --- | --- | --- |
| A1 | goal | When stated, or again by a schedule or a trigger (ruling 3). | The done-check passes, or its time or budget runs out (ruling 3). | How to get there: the steps, their order, which skill to use, inside the envelope. | A resume brief; the decisions it made; what worked, as training rows. |
| A2 | decision | When evaluated. A condition that watches is the same decision evaluated again on a trigger. | On the answer; one pass of the local model, no generated text. | The answer, when its confidence meets the bar. Otherwise it passes the question on: recorded rule, local model, agent, person. | A decision record: question, options, choice, confidence, version of the model or rule. A person's answer becomes a rule and a training row (rulings 2 and 4). |
| A3 | work until done | With its goal. | The check passes, or the budget runs out. | What to try next; when to stop trying and ask. | The attempts and their outcomes. |
| A4 | context | Updated when something is observed: an outcome, a failure, an answer. | Never done. A fact expires unless it is observed again (N6 (todo 74e500777fa5, no sprint)). | What is worth keeping, and what is relevant to recall for a task. | Itself: facts with when and how each was observed. |
| A5 | skill | When a task is stated. Adapted when it fails for a reason local to this machine. | Its @ensure check passes. | Which skill fits, or that none does; how to adapt one to this machine. | This machine's own variant beside the shared skill; the outcome, as training for the selector. |
| A6 | level and envelope | Set by the owner. Never raised by the agent itself. | Not applicable: it holds for the run. | Nothing. The runtime enforces it; no model decides whether a limit applies. | A record of every allow, yield, override and safe stop. |
| A7 | ask | When a decision is unsure, or the work would leave its envelope. | Answered. The answer is offered back as a rule and kept as a training row. | Whom to ask: the cheapest source that surely has the answer. Whether the question is fit to put to a person. | The question with its answer. Today an approval request is deleted once answered (the gap 762 D2 closes). |
| A8 | trigger | On an event or a time: a file changes, a check starts failing, a message arrives, a schedule fires. | Each firing ends with the run it started (ruling 3). | Whether the event is worth acting on. | What fired and what followed. |

## What it is built on

    cut -f1,2,9-11 docs/agentic-constructs-catalogue.tsv | bashy lens -f tsv -t md

| id | construct | lowers_to | envelope_and_stop | degrades |
| --- | --- | --- | --- | --- |
| A1 | goal | Planned: bashy autopilot run (762 D8) over genie, with the shipped @guard and @confirm point. Not shipped: bashy autopilot is absent on the inspected build. | Effect cap, working tree, budget, done-check. Safe stop: no new side effects, work left on its own branch, resume brief, one item in the approval queue. | At observe it reports what it would do. With no model it yields (status 6) with the goal as the question. |
| A2 | decision | Shipped: enums and the exhaustive switch, status 6. Built in nanopipe: the decide stage and nanopipe decide --json (759 D2a, D2b). Planned: bashy decide (760 N3). Not shipped: bashy decide is absent on the inspected build. | The bar is set by the owner per run and can only be made stricter inside (ruling 2). A decision chooses inside its limits and never widens them. Stop: unsure, status 6. | With no model: a recorded rule if there is one, otherwise ask (status 6). |
| A3 | work until done | Shipped in Bash: until CHECK; do STEP; done, with the steps spelled out. Planned: the done-check of bashy autopilot run (762 D8), where the steps are not given. | Same as the goal it belongs to. | Same as the goal it belongs to. |
| A4 | context | Shipped: bashy kb (search, retro). Planned: per-outpost ambience facts (N6 (todo 74e500777fa5, no sprint)) and decision records (760 N5). | Private facts stay on the machine unless the owner opts in (760 N5). It takes no action, so it has no safe stop; it is bounded by expiry. | With no model: a keyword search of the kb. |
| A5 | skill | Shipped: skill-scripts (the skill fence), bashy skill, bashy commands add, bashy shape, @require, @ensure and @guard. Planned: the selector (nanopipe 761 K3, optional) and the resolution order (N6 (todo 74e500777fa5, no sprint)). The converter (761 K5) was descoped 2026-11-30; writing a skill has no owner. | The @guard effect cap. A generated or adapted skill is used only after --check, the sandbox and a guarded dry run pass; it is kept as a shapeware spec with a version (ruling 5). Stop: no skill fits, ask. | With no model: lookup by exact name, as today. |
| A6 | level and envelope | Shipped: @guard, @confirm, @contain, @limit, @timeout, the per-agent permission modes, the approval queue. Planned: @autopilot (D7, todo 5c8541375bc0, no sprint), the autonomy dial (762 D6). | It is the envelope: effect cap, working tree, budget, done-check. The high-impact effects always wait for a person. | Needs no model. |
| A7 | ask | Shipped: status 6 with a resume form, bashy approve, bashy form. Planned: the who-to-ask route (762 D1), decision events (D2), answers become rules (D3). | The asking rule: only what the person surely can and alone can answer, in plain words. It ends in an answer, or stays yielded with a resume brief. | Needs no model: the question goes to a person. |
| A8 | trigger | Shipped: bashy schedule (cron, interval, at). Not found on the inspected build: a trigger on an event other than time. | A firing spends from the budget of the run it starts; with none left it does not start. | Needs no model: the schedule fires and the run asks. |

## Admission

The five tests of [agentic-constructs.md](agentic-constructs.md) section 4:
(1) a start shape stock Bash rejects, (2) lowers to shipped mechanisms,
(3) inert with the dialect off, (4) bounded, (5) degrades. A test is marked
on paper here; none of this is implemented.

    cut -f1,2,12-16 docs/agentic-constructs-catalogue.tsv | bashy lens -f tsv -t md

| id | construct | t1_shape | t2_lowers | t3_inert | t4_bounded | t5_degrades |
| --- | --- | --- | --- | --- | --- | --- |
| A1 | goal | pass: @autopilot(...) and agentic goal(...) { are Class R; the word forms are Class E and are not proposed | pending: needs 762 D8 | pass: an absent decorator is identity; the verb form needs no dialect | pass: an envelope and a done-check are required | pass |
| A2 | decision | pass: v := decide(...), switch decide(...) { and if decide(...) { are Class R; if bashy decide ...; then is plain Bash | pending: needs 760 N3; no measured accuracy until 759 D3; the typed result relies on Sprint 763 | pass | pass | pass |
| A3 | work until done | pass: agentic until(...) { is Class R; the word form is Class E | pending: needs 762 D8 | pass | pass | pass |
| A4 | context | pass: @recall(...) and facts := recall(...) are Class R | partly: kb is shipped; ambience facts need N6 (todo 74e500777fa5, no sprint) | pass | not applicable: it holds facts and acts on nothing; expiry is the bound (planned) | pass |
| A5 | skill | pass: r := skill(...) and skill(...) are Class R; the word form is Class E | partly: lookup by name is shipped; lookup by meaning needs 761 K3; writing one has no owner (761 K5 descoped) | pass | pass, but only as sound as the accepting checks (Sprint 763) | pass |
| A6 | level and envelope | pass: @autopilot(...) is Class R. The session builtin autopilot LEVEL is Class E, gated to where the agentic extensions are on (762 decision 3) | pass: it composes shipped decorators; the composing decorator is planned | pass: with no level set, behaviour is unchanged | pass: it is the bound | pass |
| A7 | ask | pass: a := ask(...) and ask(...) are Class R; return 6 is plain Bash | pass: the core is shipped | pass | pass | pass |
| A8 | trigger | pass: @on(...) is Class R; the word form is Class E | partly: time is shipped; other events have no shipped mechanism and no owning story | pass | pass: every run it starts ends (ruling 3) | pass |

## First slice, status and owner

    cut -f1,2,17-19 docs/agentic-constructs-catalogue.tsv | bashy lens -f tsv -t md

| id | construct | first_slice | status | owner |
| --- | --- | --- | --- | --- |
| A1 | goal | bashy autopilot run --goal TEXT --until CMD (a verb, no grammar) | planned | 762 D8 |
| A2 | decision | if bashy decide QUESTION; then ... with status 0 yes, 1 no, 6 unsure (no grammar) | planned | nanopipe 759; 760 N3 |
| A3 | work until done | None of its own: the --until of the goal's first slice | planned; probably not a separate construct, it is a goal that is tried more than once | 762 D8 |
| A4 | context | bashy kb search TEXT, as today | partly shipped | N6 (todo 74e500777fa5, no sprint), N5 |
| A5 | skill | bashy skill by name, as today; by meaning after 761 K3 | partly shipped | nanopipe 761 K6 (gaps in shipped skill support), K3; N6 (todo 74e500777fa5, no sprint) |
| A6 | level and envelope | The autonomy dial at the existing guard and confirm point (762 D6) | planned on shipped parts | 762 D5, D6 |
| A7 | ask | Status 6 and bashy approve, as today | core shipped | 762 D1, D2, D3 |
| A8 | trigger | bashy schedule add ... -- bashy autopilot run ..., once the goal's first slice exists | partly shipped; added to the catalogue because ruling 3 needs it | none yet |

## Candidate shapes, measured

Thirty candidate shapes, each parsed (never executed) by GNU Bash 5.3.15 and
by bashy's own engine with the existing start-site tool
(`bashsharp-tests/tools/startsites/classify.sh`, given this list through its
`SHAPES` setting). Class R: stock Bash rejects the shape, so claiming it
breaks no script. Class E: stock Bash accepts it, so it is an ordinary
command today and would need a table row and an escape to be claimed.
The two parsers agreed on all thirty: 14 Class R, 16 Class E.

    bashy lens -f tsv -t md docs/agentic-constructs-shapes.tsv

| id | construct | class | bash_5_3 | bashy | shape |
| --- | --- | --- | --- | --- | --- |
| goal-decorator | goal | R | reject | reject | @autopilot(level: "approve", until: 'test -f out') |
| goal-block-kw | goal | E | accept | accept | goal "ship the report" { |
| goal-block-agentic | goal | E | accept | accept | agentic goal "ship the report" { |
| goal-call-block | goal | R | reject | reject | agentic goal("ship the report") { |
| goal-verb | goal | E | accept | accept | bashy autopilot run --goal "ship the report" --until 'test -f out' |
| decide-if-verb | decision | E | accept | accept | if bashy decide "is it safe?"; then echo y; fi |
| decide-short-call | decision | R | reject | reject | v := decide(Verdict, "is it safe?") |
| decide-switch | decision | R | reject | reject | switch decide(Verdict, "is it safe?") { |
| decide-if-call | decision | R | reject | reject | if decide("is it safe?") { |
| decide-bare-word | decision | E | accept | accept | decide "is it safe?" |
| until-shell | until | E | accept | accept | until test -f out; do bashy genie "write out"; done |
| until-agentic-call | until | R | reject | reject | agentic until(test -f out) { |
| until-agentic-word | until | E | accept | accept | agentic until test -f out { |
| context-verb | context | E | accept | accept | bashy kb search "ssh to the build host" |
| context-decorator | context | R | reject | reject | @recall("ssh to the build host") |
| context-short-call | context | R | reject | reject | facts := recall("ssh to the build host") |
| skill-short-call | skill | R | reject | reject | r := skill("resize the images", dir) |
| skill-bare-call | skill | R | reject | reject | skill("resize the images", dir) |
| skill-verb | skill | E | accept | accept | bashy skill run resize-images ./photos |
| skill-word | skill | E | accept | accept | skill "resize the images" ./photos |
| level-decorator | level | R | reject | reject | @autopilot(level: "auto", effects: "read,write", budget: "10m") |
| level-builtin | level | E | accept | accept | autopilot approve |
| level-verb | level | E | accept | accept | bashy autopilot level approve |
| ask-short-call | ask | R | reject | reject | a := ask("which branch?", Branch) |
| ask-bare-call | ask | R | reject | reject | ask("which branch?") |
| ask-word | ask | E | accept | accept | ask "which branch?" |
| ask-return-6 | ask | E | accept | accept | return 6 |
| on-decorator | initiative | R | reject | reject | @on("file-changed", "./spec") |
| on-word | initiative | E | accept | accept | on file-changed ./spec { |
| on-verb | initiative | E | accept | accept | bashy schedule add --every 1h -- bashy autopilot run --goal x |

Measured on a macOS arm64 dev box with bashsharp-tests `40d1d8cc` and a local
bashy build reporting `db9a7c9-dirty`; not repeated on Linux or Windows.

## What the catalogue shows

- **Every construct has a form that needs no grammar.** A verb or plain Bash
  covers the first slice of each: `bashy autopilot run`, `if bashy decide`,
  `until`, `bashy kb`, `bashy skill`, status 6, `bashy schedule`. Grammar is
  a later step, and for each construct a Class R shape exists when it is
  wanted: the called decorator `@name(...)`, the typed call `v := name(...)`
  and `agentic name(...) {`.
- **The word forms are all Class E.** `goal "..." {`, `decide "..."`,
  `ask "..."`, `skill "..." args`, `on event {` are ordinary commands in
  stock Bash. They are recorded so that nobody proposes them later.
- **No construct fails a test outright.** Test 2 is the one that is pending:
  the goal, the decision and work-until-done wait on Sprint 762 D8 and Sprint
  760 N3, and `bashy autopilot` and `bashy decide` do not exist on the
  inspected build.
- **Work-until-done is probably not its own construct.** It is a goal that is
  tried more than once; its row is kept to record that.
- **The trigger was added.** The design note lists seven constructs. Ruling 3
  (every run ends; long-lived work is started again by a schedule or a
  trigger) needs something that starts a run, so it has a row. Time is
  shipped (`bashy schedule`); a trigger on any other event has no shipped
  mechanism and no owning story.
- **Two rows rest on Sprint 763.** The decision returns a typed value and a
  generated skill is accepted by `--check`; both are only as sound as the
  typed core.

## What was inspected

The start-site tool and its corpus; the verbs present on the dev build
(`approve`, `genie`, `model`, `kb`, `skill`, `shape`, `schedule`,
`commands add`, `weave autopilot`; `decide` and `autopilot` absent); the
decorators in bashy's agentic layer (`bashy/internal/agentos/decorators*.go`
names `confirm`, `contain`, `limit`, `timeout`; `@guard`, `@require` and
`@ensure` are used in the tour); and the code inspection recorded in
`sprint-762-agent-self-decision-making.md` the same day. Not read: the
evaluator in `sh/interp`, and how each decorator is enforced.
