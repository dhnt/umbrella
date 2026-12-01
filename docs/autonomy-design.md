# Autonomy design: level, envelope and safe stop

Status: v1, 2026-12-01. Sprint 762 story D5 (`d0c3bb084f5b`). A design note: no product code, no new
story, no change to an acceptance beyond the corrections listed in sections 9 and 10.
Spec: [sprint-762-agent-self-decision-making.md](sprint-762-agent-self-decision-making.md), section
"Autonomy and autopilot". Plan: [sprint-762-master-execution-plan.md](sprint-762-master-execution-plan.md).

This note is also the home of the contract the agentic constructs share
([agentic-constructs.md](agentic-constructs.md), section 5); see section 7.

## 1. Summary

- An owner sets one **level** (`observe`, `approve`, `auto`) and one **envelope** (effect cap, working tree,
  budget, done-check) for a run. The run works inside them and ends in a recorded **safe stop** when it
  cannot.
- Every part reuses a shipped mechanism at a named code point. The level and envelope are read at two
  existing handlers in bashy's agentic layer. **No change to the shell engine is needed** (section 8).
- With no level set, both handlers take exactly the path they take today.
- Truly new: one session state value, three small behaviours at the two handlers, one front-door verb, one
  record file, and the run loop (section 11).
- Corrections to the stories: five for D6, four for D8 (sections 9 and 10). The most important: once the
  owner's ruling on high-impact operations is applied, `approve` and `auto` do the same thing to a plain
  script.

## 2. Code inspected

Inspected 2026-12-01 at bashy `48a29d8a6d76`, yoke `f2b81755997d`, sh `7a7a1b0f39fc` (read only),
bashsharp `4e6f132f11c1`, coreutils `96e079612fa5`. These are the revisions the plan's wave 0 recorded as
current with origin; `bashy mod drift` reported the pins in sync.

| Code point | What it does today |
|---|---|
| `bashy/internal/agentos/agentos.go`, `wireExec` | Builds the exec-handler chain. Under `--posix` it returns early with the applet and registered-command handlers only: no audit, no confirm, no decorators. |
| same, `observingExecMiddlewares` | Puts `auditHandler` outermost (after telemetry), also for front-door verbs. |
| `bashy/internal/agentos/audit.go`, `auditHandler` | Per dispatched command: resolves effects, reads the cap from the context (`advice.CapFrom`), refuses with status 126 when `Cap.Exceeded` is non-empty, and writes `allow` or `deny` to the hash-chained audit log when a writer exists. The cap is enforced with no writer. Auditing is off unless `BASHY_AUDIT` is set (`auditEnabled`). |
| same, `effectsForCtx` | Effects from the Command Atlas, else the enclosing `@effects` declaration (`advice.VouchFrom`). |
| `yoke/pkg/policy/advice/cap.go`, `Cap`, `ParseCap`, `WithCap`, `Exceeded` | The effect cap. `WithCap` intersects with any outer cap, so a nested cap only narrows. `Exceeded` denies a command with no declared effects as `unknown`. |
| `bashy/internal/agentos/decorators.go`, `guardDecorator` | `@guard`: parses a cap and calls `advice.WithCap` for the rest of the call. |
| `bashy/internal/agentos/confirm.go`, `confirmHandler` | Per dispatched command, only when a `@confirm` call put a `confirmState` on the context: describes (`--what-if`), asks, redeems a recorded answer, or yields. Sits inside audit and outside dry-run. |
| same, `impactOf`, `confirmGate` | High impact = `destroy`, `spend`, `cred`, `priv`, an atom outside the vocabulary, or no declaration at all. |
| same, `declaredEffects` | Effects from the Command Atlas, else the operator's registered commands. |
| same, `askHumanToConfirm` | Reaches a person only when the call is attended: not `--no-input`, not `BASHY_AGENTIC`, no harness input handler, and a terminal or an attended dialog. Otherwise it reports "no channel reaches a human". |
| same, `raiseConfirmApproval`, `emitConfirmYield` | On no channel: raises one approval (`ask.Raise`) and exits 6 with one line naming the operation, its token and the resume form. After a yield no governed operation runs in that call. |
| same, `resumeAnswer` | A "yes" is honoured only by redeeming a recorded decision (`ask.Resolve`), matched on source, token, session and exact argv, once. |
| `coreutils/pkg/weavecli/envelope.go`, `ExitInputRequired` | Exit status 6. |
| `yoke/pkg/ask/approval.go`, `Raise`, `Decide`, `Resolve`, `DecisionRetention` | The one approval queue. `Raise` is idempotent per source, token and session. `Decide` is first-writer-wins. A decided request is dropped after one hour. `DenyUnanswered` records a timeout as a denial. |
| `bashy/internal/agentos/atlas.go`, entry `approve` | `bashy approve` carries the `priv` atom. |
| `yoke/pkg/acp/approval.go`, `ApprovalHandler` | Agent permission modes `auto`, `ask`, `review`, `deny` for a launched agent's permission requests, through the same queue. |
| `bashy/internal/agentos/dryrun.go`, `dryRunHandler`, `dryRunOpenHandler` | `--dry-run`: external commands are printed and skipped; a write-open returns a discard handle. Active only when the dry-run option is on. |
| `bashy/internal/agentos/decorators_std.go`, `timeoutDecorator` | `@timeout`: a context deadline, status 124. |
| `bashy/internal/agentos/contain.go`, `limit.go` | `@contain` (kernel-enforced network off for child programs), `@limit`, and the host floors in agent mode. |
| `yoke/pkg/weave/weave_autopilot.go`, `runWeaveAutopilot`, `runWeaveAutopilotLoop` | The queue runner: one orchestrator lease, a roster with failover, an optional review agent. |
| `bashy/internal/agentos/shape_local.go`; `yoke/pkg/shape/service.go` `Verify`, `Approve`; `program_runtime.go` `HostUndo` | Shaping: verify, approve (the activation gate, which logs its decision), undo. |
| `bashy/cmd/bashy/main.go` `init`; `bashsharp/cli/main.go` `registerDefaultFuncs`; `agentos.go` `PreambleFor`, `alwaysShimVerbs` | Bare names such as `weave` are shell functions defined from a preamble. The preamble hook is set only when the program runs as `bashy`, not through a link named `sh` or `bash`, and never in the separate `bash` program. It is applied with no check for `--posix`. |
| `sh/interp/builtin.go`, `IsBuiltin`, case `awd` | The engine's own extension builtins are compiled into the engine. |

## 3. What the inspection found

These change what the stories must do.

1. **The level can sit at the two handlers with no engine change.** Both are closures built in `wireExec`.
   A session value passed to them when they are built is enough; nothing has to ride the engine's context.
2. **The two handlers classify a command from different sources.** `auditHandler` uses the atlas and then
   the script's own `@effects` declaration. `confirmHandler` uses the atlas and then the operator's
   registered commands. Under a level this matters: a script written by the agent could declare an unknown
   command harmless. Under a level, a command is known only through the atlas or the operator's registered
   commands; a script's own declaration does not make an unknown command known. This is one lookup order
   over the same sources, not a second effect list.
3. **The handler chain does not exist under `--posix`.** A level set there would be silently unenforced.
   D6 must refuse to start a `--posix` shell with a level set (fail closed, one line on stderr). With no
   level set, `--posix` is untouched.
4. **Only dispatched commands reach the handlers.** Redirections (`> file`), shell builtins and anything a
   child program starts do not. The comment on `auditHandler` says the same: it "never reaches across an
   execve". So the level has the strength of `@guard`: it stops mistakes and drift inside the shell bashy
   runs. It is not a sandbox. A hard boundary is `@contain` or the sandbox tier, and the note does not
   claim more. Redirections can be covered with the engine's existing open-handler option; see 4.2.
5. **`approve` and `auto` meet at the same rule.** Owner decision 2 makes high-impact and unknown
   operations wait at every level, and `impactOf` already lets every other in-cap operation run. So for a
   plain script the two levels act the same. Section 4.1 says where they differ.
6. **An agent cannot settle its own request through its shell.** `bashy approve` carries `priv`, so under
   any level it waits for a person like every other high-impact operation.
7. **A bare `autopilot` name can only be a preamble function, and the preamble does not know about
   `--posix`.** See section 8.

## 4. Design

### 4.1 Levels

Order, narrowest first: `observe`, `approve`, `auto`, then no level. Setting a level where there was none
narrows. Moving right, or removing a level, widens.

| Level | Behaviour | Reuses | Code point |
|---|---|---|---|
| `observe` | Reads and pure commands run. Every other operation is described on stderr and not run. | `--what-if` | `confirmHandler` with mode `confirmWhatIf` |
| `approve` | Operations inside the cap run. High-impact and unknown ones ask an attended person, else wait in the queue and the call exits 6. A launched agent gets permission mode `ask`. | `@confirm`, the queue, exit 6, agent permission modes | `confirmHandler` default mode; `impactOf`; `raiseConfirmApproval`; `emitConfirmYield`; `acp.ApprovalHandler.Mode` |
| `auto` | The same at the shell. A launched agent gets permission mode `auto`. The envelope may not name `destroy`, `spend`, `cred` or `priv`. | the same | the same |
| none | Today's behaviour, byte for byte. | - | both handlers return through their existing first branch |

Where `approve` and `auto` differ in the MVP: the permission mode handed to a launched agent (`ask` or
`auto`), and the envelope each accepts (`approve` accepts an envelope that names a high-impact atom, and
each such operation still waits; `auto` refuses that envelope when it is set). Later differences: shaping
activation (D9), and any high-impact atom the owner later allows inside an `auto` envelope.

**Who is a person.** The shipped test, unchanged: `askHumanToConfirm` for an attended call, otherwise a
decision in the queue made through `bashy approve`, which an agent's own shell cannot run under a level
(finding 6).

**Raising.** An agent never raises its own level. A request to widen (move right, or remove the level) is
a high-impact operation: it is asked or queued exactly like one, takes effect only by redeeming the
recorded decision (`ask.Resolve`, once), and is recorded. A request to narrow takes effect at once.

**Nesting.** Inside one shell the level only narrows: the handlers keep the narrowest level they have seen
and ignore a wider one. A child shell inherits the level through its environment, the way `BASHY_SPRINT`
and the session claim already travel. A child that asks for a wider level is refused. A child started with
the level stripped from its environment is outside what this layer can see (finding 4); the note records
that as a limit, not as a guarantee.

### 4.2 Envelope

| Part | Meaning | Reuses | Code point |
|---|---|---|---|
| Effect cap | The atoms the run may use: the same eleven. | `@guard` | `advice.ParseCap`; `advice.WithCap` applied at the top of `auditHandler`, so a nested `@guard` intersects with it; `Cap.Exceeded` |
| Working tree | The directory the run may change. | weave workspace and branch; the claim guard; `@contain` for a hard boundary | `yoke/pkg/weave`; `claimGuardMiddleware`; `containHandler` |
| Budget | Wall time, steps, and tokens or dollars where the worker reports them. | `@timeout` | a context deadline as in `timeoutDecorator`; held by the run loop (D8) |
| Done-check | A command; status 0 is done. Run by the runner, never by the worker. | exit status; later `@ensure` | D8 run loop |

Rules:

- **No model decides whether a limit applies.** The cap check is `Cap.Exceeded`; the high-impact check is
  `impactOf`. Both are table lookups.
- **A decision chooses among actions inside the envelope and never widens it.** A learned decider may
  later pick the next step. It has no path to the cap, the level or the budget.
- **Outside the cap, under a level:** the operation is not run, one approval is raised, and the call exits 6
  with the resume form. Without a level, `@guard` keeps today's status 126.
- **The logged override.** A person who allows a queued out-of-cap operation is the explicit override. It is
  redeemed once through `ask.Resolve` (same session, same argv) when the command is run again, and recorded
  as a `guard` row with choice `override`. There is no flag an agent can pass to override.
- **Working tree, honestly.** The handlers do not see which files an external command writes. In the MVP
  the working tree is kept by running in the run's own weave workspace and branch, and by refusing
  write-redirections outside it through the engine's existing open-handler option
  (`interp.OpenHandler`; `dryRunOpenHandler` is the shipped dry-run form of it). At `observe` the same
  handler discards writes, as dry-run does. It is installed only when a level is set. A run that must be held to its tree against a misbehaving child
  program uses `@contain` or the sandbox tier.
- **Budget is nested.** A run inside a run gets a share of the outer budget and can never hold more
  (ruling 6). Token and dollar accounting is not designed here: D8 inspects `yoke/pkg/llmbudget` before
  relying on it, and the MVP budget is wall time and step count.

### 4.3 Safe stop

Causes: the envelope is left, the budget is spent, the done-check never passes, a stop is requested.

| Step | Reuses | Code point |
|---|---|---|
| Start no new side effects | the rule after a yield | `confirmState.yielded` branch in `confirmHandler` |
| Leave the work on its own branch, never merged, pushed or deployed | weave workspace | `yoke/pkg/weave` |
| Write a resume brief | the resume form of a yield; D8 inspects `bashy handoff` before writing a new format | `emitConfirmYield` |
| Release claims | `bashy claim` | the claim store |
| Raise one plain-words item | the queue | `ask.Raise` with a new source value `autopilot` |
| Graceful first, forced only if ignored | context cancel, then the process group | `interp.ExecProcessGroups`, already used for sessions |

A safe stop is a recorded outcome, not an error. Every run ends: the done-check passes, or the time or
budget runs out, or it is stopped (ruling 3). Long-lived work is started again by `bashy schedule` or a
trigger; a run never waits forever.

### 4.4 Escalation

Anything outside the envelope goes to the who-to-ask route (D1): a recorded rule first, then the local
model slot, then an agent, then a person. A question that reaches a person must pass the asking rule. The
queue item is the only thing the person sees. Two goals that disagree are settled by whoever is above
both: the program, then the sprint manager, then the owner (ruling 4).

"The run continues with whatever does not depend on the answer" is a property of the run loop, not of
the shell. Inside one shell call the shipped rule holds: after a yield, nothing with a side effect runs.
The run loop (D8) is what may go on to another step.

### 4.5 Records

Every allow under a cap or level, every deny, yield, override, level change and safe stop is one row in
the decision record (section 5). The record does not replace the audit log or the room timeline; it links
to them. `autopilot status` (not in the MVP) reads these rows.

## 5. Decision record

One schema for all five kinds. D2 implements it and wires `approval` and `guard`; D1 writes `route`, D3
`answer`, D6 `level` and guard rows under a level, D8 `stop`. Agreed with the D2 agent on 2026-12-01,
including `level` and `stop` as two values for the fifth family. D2 places the writer in `yoke/pkg/decision`
and the file at `decisions/decisions.jsonl` under the bashy home directory. If D2's code and this table
differ in a spelling at merge, the conductor's cross-check settles it and this table is corrected.

One JSON object per line, append-only, local, mode 0600. Nothing leaves the machine. An outcome or a
reversal is a later row that points back; rows are never edited.

| Field | Type | Meaning |
|---|---|---|
| `schema` | string | `bashy-decision-v1` |
| `id` | string | unique id of this row |
| `at` | string | time, RFC 3339, UTC |
| `kind` | string | `approval`, `guard`, `route`, `answer`, `level` or `stop` (`level` and `stop` are the fifth family) |
| `question` | string | the question in plain words; for `guard` the rendered operation |
| `key` | string | stable hash of the normalised question and options: the rule key (D1, D3) and the replay key |
| `options` | list of `{id, label}` | what could be chosen |
| `choice` | string | the option chosen (values below) |
| `reason` | string | why, when given |
| `confidence` | number 0 to 1 | only when a model decided |
| `decider` | `{kind, id, version, on_behalf_of}` | `kind` is `person`, `rule`, `model`, `agent` or `runtime`; `version` is the version of the rule or model |
| `via` | string | how it was reached: the queue's values (`human`, `review`, `timeout`, `chat`, `acp`) or `runtime` |
| `authority` | string | what was relied on: `cap:<atoms>`, `level:<name>`, `kb:<page>#<key>`, `approval:<id>` or `owner` |
| `subject` | `{argv, effects, token, cwd}` | the operation; `argv` passes the audit redaction first |
| `actor` | object | who asked or ran it, as the audit log records an actor |
| `scope` | `{run, session, sprint, story, level, cap}` | where it happened and under which limits |
| `links` | `{approval_id, audit_hash, trace_id, span_id}` | the matching approval, audit record and trace |
| `ref` | string | id of an earlier row this one completes |
| `outcome` | `{status, exit}` | on a later row: `ok`, `failed` or `undone` |
| `reverses` | boolean | on a later row: the earlier decision was reversed |
| `labelled` | boolean | a person's answer kept as a training row |
| `replay` | object | what a replay needs beyond the question and options |

Values of `choice` by kind:

| Kind | Values |
|---|---|
| `approval` | the option id; `allow` or `deny` for a yes/no |
| `guard` | `allow`, `deny`, `yield`, `override` |
| `route` | the source chosen: `rule`, `kb`, `model`, `agent`, `manager`, `person`; `refused` when the asking rule stopped it |
| `answer` | the answer's option id (`answered` for a free-text answer, kept in `replay.answer`), or `rule` on the row that accepted it (D3, 2026-12-01) |
| `level` | `set`, `narrow`, `raise`, `refuse` |
| `stop` | `done`, `envelope`, `budget`, `done-check`, `requested`, `forced` |

Guard rows are written only under an active cap or level, and for every deny and override. Not for every
command. In D2 the `override` row is written where it exists today: a yielded `@confirm` operation that
a person allowed and that was then run (`resumeAnswer`). D6 adds the same row for out-of-cap operations
under a level.

## 6. Exit status

| Status | Meaning | Where |
|---|---|---|
| 0 | yes; done | everywhere |
| 1 | no; the done-check failed | everywhere |
| 6 | unsure, or a person is needed; the call has yielded | `weavecli.ExitInputRequired` |
| 124 | time ran out | `timeoutDecorator` |
| 126 | refused: outside a `@guard` cap with no level, or declined by a person | `capDeniedStatus`, `confirmDeclinedStatus` |

## 7. The shared contract

The contract the agentic constructs build to, stated once (owner-approved 2026-11-30).

1. **Types.** A choice question returns an enum member, a yes/no question a boolean, a score an ordered
   level. The exhaustive `switch` makes the program handle every outcome.
2. **Exit status.** Yes is 0, no is 1, unsure is 6. `if bashy decide ...; then` needs no new grammar.
3. **One rule for unsure.** A recorded rule first, then the local model, then an agent, then a person, whose
   answer is offered back as a rule. This is the who-to-ask order of D1. No decision point has its own
   fallback.
4. **Guards win.** A decision chooses among actions inside the envelope and never widens it.
5. **Skill signature.** A skill declares typed inputs, a typed result and its `@require`, `@ensure` and
   `@guard`.
6. **Skill resolution order.** The outpost's own variant, then the shared skill, then a newly generated one.
7. **Record and replay.** Every decision is recorded with its question, options, choice, confidence and the
   version of the model or rule that decided (section 5). A run can be replayed from its recorded decisions.
8. **Rollback.** Promotion and rollback apply to skill variants as they do to models.

The owner's rulings of 2026-11-30, as this design applies them:

- **The interpreter never calls a model.** The level, the cap check and the high-impact check are lookups
  in the handlers. A construct hands work to a model route the owner set up; the handlers do not.
- **Every run ends.** Done-check passes, or time or budget runs out. Long-lived work is restarted by a
  schedule or a trigger.
- **Disagreement goes up.** Two goals that disagree are settled by whoever is above both.
- **Agency is nested, and the level outside holds the budget.** A nested level or cap only narrows; a nested
  run spends from its parent's budget.

## 8. Owner decisions, applied

1. **Names.** `observe`, `approve`, `auto`. Applied throughout.
2. **High-impact atoms and unknown commands always wait for a person.** Applied at `impactOf`, which already
   has exactly this set and already treats an undeclared command as high impact. An `auto` envelope that
   names `destroy`, `spend`, `cred` or `priv` is refused when it is set. Finding 2 closes the one gap: under
   a level a script cannot declare an unknown command known.
3. **The bare `autopilot` name.** Confirmed in the code, with one condition.
   - The gating exists: bare names are preamble functions, and the preamble is defined only when the
     program runs as `bashy`. Through a link named `sh` or `bash`, and in the separate `bash` program, no
     such function exists and a program named `autopilot` on `PATH` is found as before.
   - The condition: the preamble is also applied under `bashy --posix`, where the agentic handlers are
     absent. A bare `autopilot` there would hide a `PATH` program and enforce nothing. So the bare name
     may ship only if the preamble leaves it out under `--posix`. That needs the preamble hook in the
     command-line front (`bashsharp/cli`) to pass the mode. It is a change to the front, not to the engine.
   - The other way to make a bare builtin, the way `awd` is one, is an edit inside the engine. That is not
     authorized.
   - A preamble function runs the verb as a child, so it cannot change the level of the shell that called
     it. A bare builtin that "sets the level for this shell" would need the engine route. The form that
     works without it is `bashy autopilot level LEVEL -- COMMAND`, which runs the command under the level.
   - Result for the MVP: only `bashy autopilot` ships, as the descope already says. The bare name stays
     off until the front can gate it and the owner asks for it.
4. **No engine change.** Confirmed. Nothing in this design edits `sh`. Every hook used
   (`interp.ExecHandlers`, `interp.Decorators`, `interp.OpenHandler`) is already exported by the engine. The
   first two are in use today; the open handler is used today only in its dry-run form and would be
   installed only when a level is set. The frozen-baseline policy is not engaged, and no go is requested.

## 9. D6 (autonomy dial): confirmed, with five corrections

Confirmed: the verb `bashy autopilot level`; the three levels; enforcement at `auditHandler` and
`confirmHandler`; nested levels only narrow; raising needs a person and is logged; high-impact and unknown
operations wait at every level; no bare builtin; no level means no change.

Corrections:

1. **The surface is `bashy autopilot level LEVEL [envelope] -- COMMAND`**, plus `bashy autopilot level` to
   print the level in force. A front-door verb cannot change the level of the shell that called it, so
   "for a session and its children" means the command it starts and that command's children.
2. **The test for "the same script under each level" expects `approve` and `auto` to act the same** on a
   plain script. The tests that tell them apart are the permission mode given to a launched agent and the
   refusal of an `auto` envelope that names a high-impact atom.
3. **Refuse `--posix` with a level set**, and test it.
4. **One lookup order under a level** (atlas, then the operator's registered commands; a script's own
   declaration does not count), and a test in which a script declares an unknown command harmless and the
   command still waits.
5. **State the limit and test the abnormal inputs.** The acceptance list gains: a write-redirection at
   `observe` writes nothing; a write-redirection outside the working tree is refused; `eval`, `command`,
   `env`, an absolute path, a background job and a pipeline are each classified like the plain command; a
   child that asks for a wider level is refused. The story records that a child program's own children are
   not governed without `@contain`.

Three handler behaviours make up the change: the session cap applied in `auditHandler`; a session default
for `confirmHandler` when no `@confirm` call set one; and, under a level only, a yield in place of status
126 for an out-of-cap operation.

## 10. D8 (autopilot run and stop): confirmed, with four corrections

Confirmed: `bashy autopilot run` and `stop`; a command as the done-check; the four causes; the safe stop
steps; graceful before forced; no second queue runner.

Corrections:

1. **In the MVP a yield from a step is the cause "envelope left".** The step exits 6, the run ends in the
   safe stop, and the one item raised names the pending operation. Going on with other steps while an answer
   is pending needs a resumed run, which is not in the MVP.
2. **"Done-check never passing" needs a number.** The run takes a maximum step count; reaching it with the
   check still failing is that cause. The check is run by the runner after each step, under the same
   envelope, and its status is read as in section 6.
3. **The MVP budget is wall time and step count.** Tokens and dollars are counted only where the worker
   reports them, after D8 inspects `yoke/pkg/llmbudget`.
4. **A run sets one stable session id** for all its steps (the session claim that `confirmSession` already
   reads), so a decision made in the queue matches the operation when it is run again.

The later handoff of queues to `bashy weave autopilot` passes the level and envelope to the orchestrator it
starts (`runWeaveAutopilotLoop`); nothing in the lease or roster logic changes.

## 11. What is new

Everything else in this note is shipped.

1. One session value (level, cap, working tree, budget, run id), read once when the handler chain is built.
2. Three behaviours at the two handlers (section 9, last paragraph).
3. The open handler used outside dry-run, for write-redirections under a level.
4. The verb `bashy autopilot` with `level`, `run` and `stop`.
5. The queue source value `autopilot`.
6. The decision record (D2) and its `level` and `stop` rows.
7. The run loop: step, done-check, budget, safe stop.

Not built: a policy engine, a second effect list, a second queue, a model that classifies actions.

## 12. D7 and D9, later

**D7, the `@autopilot` decorator.** It would be one more entry in `nativeDecoratorSet`, beside `guard` and
`confirm`, and would put the same session value on the context for one call: `advice.WithCap` for the
effects, the confirm state for the level, the deadline of `timeoutDecorator` for the budget, and the
`@ensure` path for `until`. It needs no grammar and no engine change, because decorator arguments are
already parsed. It should wait until D6 has been measured, as the descope says.

**D9, autonomous shaping.** The level would be read at one place, `Service.Approve` in `yoke/pkg/shape`,
which already logs each activation decision. At `auto`, a candidate whose `Verify` verdict passes and whose
change needs no high-impact atom is activated without asking; anything else is queued as today. The safe
stop is `HostUndo` plus an incident record. It should wait for a working level and a working run.

## 13. Sources

The primary texts were read on 2026-12-01 through a fetch tool that returns extracts, so wording was
checked but not every page was read line by line; one paper was read from its full text, as marked. Where a
text differs from the spec's summary, the text wins.

| Source | Checked against the text |
|---|---|
| Glossary entry on autonomous systems (2025) | Automation runs predefined logic; an autonomous system chooses among permitted actions. The cycle is input, interpretation, decision, execution, feedback. Oversight grows with consequence and reversibility. Accountability stays with the organisation and its people. The terms "approval threshold" and "audit trail" are the spec's, not the page's. |
| University explainer on autonomous vehicles | Six levels, zero to five. Nothing on a fallback or safe stop. |
| News report on an integration vendor's autopilot | Three unnamed modes: observe only, recommend with a person's approval, fully autonomous with escalation. No detail beyond that. |
| arXiv 2506.12469, levels of autonomy for AI agents | Five levels by the user's role: operator, collaborator, consultant, approver, observer. The level is a design decision separate from capability. It also proposes a certificate stating the highest level an agent may run at. |
| Vendor study measuring agent autonomy (2026) | Corrected: full auto-approval rises with experience per **session** (about 20% of sessions for new users, over 40% for experienced ones), not per step. Experienced users interrupt more (about 9% of turns against about 5%). |
| Vendor engineering post and an independent review of a model-judged approval mode (2026) | A model classifies actions; people had accepted about 93% of prompts. The post reports 17% of overeager actions missed and says it is not a replacement for review on high-stakes systems. The review prefers limits enforced deterministically. This supports "deterministic limits first". |
| arXiv 2605.18672 | A position paper on layered assurance for agents. Its term is "autonomy envelope"; a deterministic validity verdict sits in the operational layer; a violation triggers a fallback or safe stop. |
| arXiv 2102.12981 (full text) | The black-box Simplex architecture for cyber-physical control: authority switches from an unverified advanced controller to a baseline controller. Corrected: the trusted parts are the baseline controller and the decision module; the paper does not call the monitor "simple" and does not use the word "envelope". |
| Vendor engineering post on harnesses for long runs (2026) | Agents praise their own work; separating the worker from the judge helps. Corrected: small steps with written handoffs were needed for one model generation and dropped for the next, so they are a tool, not a law. It says nothing about a graceful stop. |
| Paper 2608.01964 on a long-horizon harness | A manage, execute, audit loop: a worker's claim never changes state, an item is done only with audit evidence, and the loop ends at a round cap. |

What this changes in the design: nothing in the levels or the envelope. Two claims in the spec are now
narrower: "small steps" is kept as the MVP shape of D8 because the done-check runs after each step, not
because long runs always need it; and the safe stop rests on the runtime-assurance and position papers, not
on the long-run harness texts.

## 14. Not in scope

Product code; the bare builtin; `autopilot status`; a different agent as the judge; continuing a run from
its brief; the decorator; shaping; automatic promotion between levels; a model that classifies actions; any
change to Bash or POSIX behaviour when no level is set; any release.
