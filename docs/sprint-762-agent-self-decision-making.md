# Sprint 762: agent self-decision-making and autonomy

Status: backlog, filed 2026-11-30; owner review before start.

## Descoped to an MVP, 2026-11-30 (owner)

Seven stories, each cut to its smallest useful form. The story files carry the exact MVP text.

| ID | State | MVP |
|---|---|---|
| D2 | Kept | One decision record, kept locally, for approval questions and guard decisions. It includes what Sprint 760 N5 adds for training. |
| D4 | Kept | The kb page of the decisions agents meet. Sprint 760 N3 reads it. |
| D1 | Kept | One who-to-ask command: recorded rules and the kb first, then the sprint manager or the person; the asking rule enforced. The local model is a slot Sprint 760 N3 fills. |
| D3 | Kept | A person's answer becomes a kb rule, and a labelled row in the record. |
| D5 | Kept | The autonomy design note; it confirms D6 and D8 only. |
| D6 | Kept | The level and envelope through `bashy autopilot level`. No bare session builtin. |
| D8 | Kept | `bashy autopilot run` and `stop`, a command as the done-check, the recorded safe stop. |
| D0 | Off the sprint | The collector bug stays open on its own; D2 does not wait for it. |
| D7 | Off the sprint | The `@autopilot` decorator; follows a measured D6. |
| D9 | Off the sprint | Autonomous shaping; follows a working D6 and D8. |

Order: D5 and D2 first, then D4, D1, D3, then D6, then D8. The three stories taken off are not cancelled. The
sections below are the original spec, kept for the record; where they describe D0, D7, D9 or the parts cut
from the others, they are not in this MVP.

## Why

Today's agentic tools hand the hard questions back to people: which
approach, which tool, is this right, is it safe. Most people cannot answer
those, and even experts cannot keep up with the volume. A review of the
fleet's own records (agent memory, about 5,000 stories, 452 sprint threads,
local logs) found that nearly every correction the owner had to make was on a
technical choice a written rule, a knowledge-base page, a ledger or a peer
agent could have settled. Questions that were truly the owner's were few:
goals and scope limits, spending caps, credentials and access, protected
accounts, release go, time boxes, business priority and what counts as
acceptable.

## Rules this sprint builds into bashy

1. **Asking rule.** A question goes to a person only if (a) they surely can
   answer it, (b) only they have the answer, (c) it is in their own plain
   terms (a regular business owner could answer it without learning our
   words), and (d) it stands on its own (no internal names, numbers or codes
   they have not seen in the same message). The same holds for reports.
2. **Routes rule.** When every option delivers the result and they differ
   only in time, tokens or dollars, the agent picks the cheapest itself.
3. **Who to ask.** Choosing the recipient is itself a decision, for agents as
   well as people. Order: (1) the agent's own bashy tools and records; (2)
   peers - live agents on the same sprint, host or satellite; (3) research -
   web, GitHub, papers, vendor docs; (4) up the chain only for authority or
   when experts disagree - sprint manager, host steward, the account's
   personal assistant, then the person. Agents get structured questions with
   their context attached; people get plain words.
   This order is only the default for a novice agent, like a new hire. Every
   agent learns: each routing decision is recorded with its cost and outcome,
   and a ranker trained locally by nanopipe (Sprints 759/760) makes routing
   dynamic, fitted to the time and place of the decision (who is live, what
   this host can reach, quota and price now, what worked before). The asking
   rule on questions to people stays authoritative.
4. **Answers become rules.** Each answer a person gives is offered back as a
   rule (knowledge-base page, budget file, guard, scope test), so the same
   question is not asked twice.
5. **Decisions are recorded.** Every decision point records the question, the
   options, the choice, the reason, who decided, the authority relied on, and
   later the outcome and any reversal. Local only; nothing leaves the machine
   without opt-in.

## Autonomy and autopilot (added 2026-11-30, owner request)

Rules 1-5 say how an agent settles one question. Autonomy is the same thing
over a whole run: the agent keeps working inside limits the owner set once,
and stops safely when it reaches them. The owner asked for this to be built
into all three surfaces: the `bashy` command, the Bash shell session and the
Bash# language.

### What the study found

Sources: a glossary entry on autonomous systems, a university explainer on
autonomous vehicles and drones, a news report on an integration vendor's
"autopilot" product, and a search of current work on agent autonomy (links at
the end). Points that hold across them:

- **Automation runs a fixed sequence; autonomy chooses the action** from
  current conditions, inside stated objectives and operating limits. The
  cycle is: take in the situation, interpret it, decide, act, feed the result
  back in.
- **Autonomy is a dial, not a switch.** Vehicles use six levels. The
  integration product uses three: observe only, recommend and wait for
  approval, act and escalate. A 2025 paper defines five levels by the
  person's role (operator, collaborator, consultant, approver, observer) and
  notes that the level is a design choice, separate from how capable the
  agent is.
- **Controls grow with consequence and reversibility.** Permissions,
  approval thresholds, escalation paths and an audit trail are set by the
  owner; accountability stays with people.
- **A system has a stated operating envelope and a planned safe stop.** In
  vehicle and runtime-assurance work, a simple trusted monitor watches a
  capable but unverified controller and hands over to a safe fallback when
  the envelope is left.
- **Deterministic limits come first.** Coding agents now ship modes where a
  model decides which actions need a person; published reviews say that
  helps with approval fatigue but is weaker than limits enforced by the
  runtime.
- **Long runs need a separate checker, small steps and written state.**
  Agents grade their own work too kindly; a run needs an independent
  done-check, a record it can resume from, and a graceful stop.
- **Autonomy is earned.** Adopters start in read-only mode and move up;
  experienced users approve less often per step but step in more often.
- **Test abnormal inputs before granting authority**, not only the expected
  path.

### What bashy already has (code inspected 2026-11-30)

| Need | Already shipped |
|---|---|
| Consequence classes | eleven effect atoms on every shipped command (`bashy commands --view effects`); unknown commands fail closed |
| Hard limits | `@guard` effect cap, `@contain` (network off), `@limit` (memory, processes, disk), `@timeout` |
| Preview | `--what-if`, `--dry-run` |
| Ask only when needed | `@confirm`: high-impact operations go to a person, each bound to its exact command by a token |
| Unattended handoff | exit 6 yield with a resume form; one approval queue (`bashy approve`) |
| Per-agent mode | agent permission `auto`, `ask`, `review`, `deny` |
| Queue runner | `bashy weave autopilot`: claim, launch, verify, merge, fail over across a roster, optional review agent |
| Unattended profile | `bashy genie --yolo`, `--contained` |

The gap is not a missing mechanism. It is that these are set one by one, per
function or per agent, with no single level a person can set and read, no
declared envelope for a whole run, and no defined safe stop.

### Design: one dial, one envelope, one safe stop

**Levels.** Three, set by the owner, never raised by the agent itself:

| Level | What runs | What a person sees |
|---|---|---|
| `observe` | reads only; every other operation is described, not run | a report of what would be done |
| `approve` | operations inside the envelope; each high-impact one waits in the approval queue | approval requests in plain words |
| `auto` | everything inside the envelope, with no questions; high-impact operations still wait for a person | high-impact requests, what falls outside the envelope, and the final report |

With no level set, behaviour is exactly today's. A nested level can only
narrow the one above it, as nested guards do.

**Envelope.** What the run may do, in terms that exist today: an effect cap
(the same eleven atoms), the working tree it may change, a budget (time,
tokens, dollars) and a done-check (a command that must pass). Limits are
enforced by the runtime at the same point that enforces `@guard` and
`@confirm`. No model decides whether a limit applies. A learned decider
(Sprint 760 N3/N7) may later choose among actions inside the envelope; it
never widens it.

**Safe stop.** On leaving the envelope, spending the budget, failing the
done-check repeatedly or a stop request, the run: starts no new side
effects; leaves its work on its own branch or workspace (never merged,
pushed or deployed); writes a resume brief; releases its claims; and raises
one plain-words item in the approval queue. A stop request is graceful
first, forced only if ignored.

**Escalation.** Anything outside the envelope goes through rule 3 (who to
ask) and, if it reaches a person, must pass rule 1 (the asking rule). The
run continues with whatever does not depend on the answer.

**Record.** Every allow, yield, override and safe stop is a decision event
(D2). From those records `autopilot status` reports: questions sent to
people, interventions, overrides and safe stops per run.

### Autonomous software shaping (owner note, 2026-11-30)

The same dial applies to shaping an app. `bashy shape` already has the full
cycle (code inspected 2026-11-30): a wish becomes an isolated candidate, the
candidate is verified, previewed, approved through the sealed activation
gate, and can be undone; incidents on a working version go to a repair that
finds the root cause first; `suggest` proposes changes. What is fixed today
is where the person stands: every activation waits for an approval.

| Level | Shaping behaviour |
|---|---|
| `observe` | suggestions and incident findings are reported with a proposed change; no candidate is activated |
| `approve` | today's behaviour: candidates are built and verified, a person approves each activation |
| `auto` | a candidate that passes verification inside the app's envelope is activated without asking; the person is told what changed and how to undo it |

- **Envelope** is what the app's shapeware spec already declares: its effect
  cap, its checks contract (the done-check, judged by the independent
  certifier, not by the agent that wrote the change) and its computed release
  class, which fails closed. A budget is added per app.
- **Safe stop** is `undo` to the last version that worked, plus an incident
  record. An activation whose checks pass but which raises an incident is
  undone first and investigated after.
- **Sources of work at `auto`**: incidents and issue feeds (the field loop)
  and accepted suggestions. A new goal or a change of scope is always the
  person's wish.
- **Always a person's**: what the app is for, spending, credentials, and
  anything that reaches other people (`submit`, `release`, `offer`, `adopt`).
  The represented user and the accountable caller stay as they are today.
- **Level is per app and per represented user**, set by the owner of the app.

### Three surfaces

| Surface | Form | Notes |
|---|---|---|
| `bashy` | `bashy autopilot run|status|stop|level` | `run` takes a goal or a command, a level, an envelope and a done-check; queues go to the existing `bashy weave autopilot`, which reads the same level |
| Bash session | `autopilot LEVEL [envelope]` builtin | sets the level for this shell and its children; a script that never calls it sees no change |
| Bash# | `@autopilot(level: ..., effects: ..., budget: ..., until: ...)` | one decorator that composes `@guard`, `@confirm`, `@timeout` and a done-check; an absent decorator is identity |

### Not in the MVP

Automatic promotion between levels (the owner sets the level; bashy may
suggest); a model that classifies actions; dashboards; the collaborative
levels of the five-level scheme (those are an attended session, not a mode);
any change to Bash or POSIX behaviour when no level is set.

### Decisions (owner, 2026-11-30)

1. Level names are `observe`, `approve` and `auto`.
2. In the MVP the high-impact atoms (`destroy`, `spend`, `cred`, `priv`) and
   unknown commands always wait for a person, at every level. An envelope
   cannot list them for `auto`.
3. The Bash session gets a bare `autopilot` builtin only where bashy's
   agentic extensions are on, so a plain Bash or POSIX script still finds a
   program of that name on `PATH`. `bashy autopilot` works everywhere. D5
   confirms the gating in the code; if it cannot be done that way, only
   `bashy autopilot` ships.
4. The decorator and the decision point live in bashy's agentic layer. A
   change inside the shell engine is not authorized; if D5 finds one is
   needed, it stops and asks for an explicit go under the frozen-baseline
   policy.

## Stories

| Story | What |
|---|---|
| D0 (bug a67c0b9385bb) | The local OTel collector has not started since about 2026-11-22; root cause first |
| D1 who to ask (db0e7252) | Route each question to the cheapest source that surely has the answer; refuse to send a person a question that fails the asking rule, with a logged override |
| D2 decision events | Keep approval questions with their answers; emit usage-limit switch events and guard allow/deny/override events; link outcomes and reversals back |
| D3 answers become rules | After a person answers, offer the answer back as a rule in the right place |
| D4 decision inventory | A public kb page listing the kinds of decisions agents meet, who decides each, and the rule or source that lets an agent decide alone |
| D5 autonomy design | Design note: levels, envelope, safe stop, mapped onto shipped mechanisms; applies the owner's decisions and confirms the builtin gating |
| D6 autonomy dial | The level and envelope enforced at the existing guard/confirm point; `bashy autopilot level` and the session builtin; logged override |
| D7 `@autopilot` | The Bash# decorator composing guard, confirm, timeout and a done-check |
| D8 autopilot run | `bashy autopilot run|status|stop`: goal, done-check, budget, safe stop, resume brief; queues go to `weave autopilot` |
| D9 autonomous shaping | The level applied to `bashy shape`: verified candidates inside the app's envelope activate without asking at `auto`; undo is the safe stop |

## Relation to Sprint 760 (bashy x nanopipe)

Sprint 760 keeps the learning side: N3 (typed local decisions behind one
`bashy decide` route, widened 2026-11-30 to the full inventory), N5 (the
opt-in training-data schema, which now lists the recorded-data gaps) and N7
(train, gate, promote and roll back a local decider). This sprint delivers
the rules and the records those stories need; it does not wait for nanopipe.

## Non-goals

No new core Go verbs for D1-D4 (Bash# custom commands only). The autonomy
dial (D5-D9) is the one exception, built in by owner request on 2026-11-30,
because it acts at the same point as `@guard` and `@confirm`. No change to
who holds authority (guards stay authoritative, every guard keeps a logged
override; an agent never raises its own level); no change to Bash or POSIX
behaviour when no level is set; no training runs; no data leaves the
machine; no release is authorized by this sprint.

Rules: bashy is all you need; start every story on current heads; root cause
before any fix (CLAUDE.md). Public repo: no host names, addresses, home
paths, personal names, account ids or credentials.

## Sources for the autonomy section

- https://fulcrumdigital.com/insights-innovation/glossary/autonomous-systems/
- https://scienceexchange.caltech.edu/topics/artificial-intelligence-research/autonomous-ai-cars-drones
- https://www.constellationr.com/insights/news/boomi-launches-boomi-autopilot-aims-autonomous-integration
- https://arxiv.org/abs/2506.12469 (levels of autonomy for AI agents)
- https://www.anthropic.com/research/measuring-agent-autonomy
- https://anthropic.com/engineering/claude-code-auto-mode and
  https://simonwillison.net/2026/Mar/24/auto-mode-for-claude-code/
- https://arxiv.org/abs/2605.18672 and https://arxiv.org/abs/2102.12981
  (operating envelope, safe stop, runtime assurance)
- https://anthropic.com/engineering/harness-design-long-running-apps and
  https://huggingface.co/papers/2608.01964 (long-run harnesses)

The three pages named by the owner were read in full. The others were read
as search summaries; D5 reads the primary texts before relying on a detail.
