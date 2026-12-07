# genie as the live agent: what it could do unasked

Research and plan of 2026-12-07, on the owner's request during Sprint 809
story 15 (`bashy wakeup`). It is a proposal: it authorizes no code and
creates no stories. The account of what exists comes from a short read of
help, kb pages and design notes; each slice starts with a full inspection.
The published work below was read from search summaries, not the papers
themselves, so the figures are leads to check, not established facts.

## The owner's direction (2026-12-07)

- Discover, connect and collaborate (for agents) and survey, register and
  configure (for tools) should need no effort from a person and no prompt
  to an agent.
- These workflows are built-in bashy features, driven by bashy genie as a
  live agent that delegates to the vendor agents the person installed.
- Every tool does its own discovery, against one consistent kb, and that kb
  is measured for effect as the dhnt sentences were.

## What exists

| Piece | State |
|---|---|
| An always-on agent per host | The steward seat: a supervisor process keeps its heartbeat, relays messages and switches the backing agent. genie can be its front (answers read-only host questions, relays the rest) or its backing agent |
| A trigger without a timer | `bashy inspect context` (every agent's first call) carries notes: pending handoffs, and since story 15 "a look around is due" |
| A daily background check | The release check behind `bashy self update` (24 hours, detached, state file) |
| Limits on what runs unattended | The autonomy design ([autonomy-design.md](autonomy-design.md)): a level (observe, approve, auto) and an envelope (effect cap, tree, budget, done-check), ending in a recorded safe stop |
| Questions to a person | `ask`, `approve`, the chain of command; four kinds only (go or no-go, credential, policy, budget) |
| Memory | The kb with candidate and validated pages, `kb retro`, `graph learn` |
| Measured outcomes | `bashy capability record` stores an outcome and latency. A delegation already records one outcome, but only when genie is the caller, from the exit status alone and with no duration (found when Sprint 810 was created) |
| Repair | `bashy self heal check` and `fix`, `bashy outpost check` |

So the live agent does not need a new daemon. It needs duties, a tick, and
limits.

## What current work says

| Finding | Source | What it means here |
|---|---|---|
| Agents are reactive, scheduled or situation-aware; a proactive one is judged by what it shows and whether it should show it at all | a 2026 position paper on proactive coding agents | bashy has the first and a little of the third (first-hop notes). The missing kind is scheduled |
| The common pattern for a personal always-on agent: wake on an interval, read a short checklist, speak only if something needs attention; jobs stored locally | OpenClaw's heartbeat and automations | A checklist read on the steward's tick, quiet by default |
| Vendors now ship scheduled agents: in the vendor's cloud, or on the laptop while it is awake | Claude Code routines, Codex automations | The same job on the person's own machines is bashy's place; a laptop that sleeps needs "run when next awake" |
| The bottleneck is no longer capability but authorizing actions | commentary and a 2026 survey of proactive execution | Each duty declares its effects; read-only runs free, a change goes through the level and the chain |
| Text planted in what a proactive agent reads moved its decisions strongly in one study | a 2026 paper on prompt injection in proactive agents | A duty acts on bashy's own structured output only. Mail, pages and other agents' messages are data, never instructions |
| Far more work covers what agents store than how to check or undo it | a 2026 survey of always-on agents | Every unasked action is journalled and has an undo |
| In learned skill libraries the hard part is the lifecycle (retire, cap, verify), not writing skills | Ratchet, SkillEvolBench, EvoSkill | The kb's candidate, validated and retired states are the right frame; nothing is promoted without a passing check |
| Routing work by per-agent skill profiles and cost beats fixed routing; naive routing collapses onto a few agents | SkillOrchestra, AOrchestra, Topaz | Record outcomes per agent and task kind, route from that, keep a share for unmeasured agents |
| When to interrupt is a skill of its own | a 2026 benchmark of proactive assistants | One digest, not a stream of notices |

## Review of Sprint 809 in this light

| Story | What genie could do unasked once it exists |
|---|---|
| 1, 2, 7, 9, 15 (built) | Run the survey when due and connect new tools within the level the owner set |
| 16 | The first run after install; the measurement of the guide |
| 3, 4 | Deliver a message to a running session of any tool, so genie can hand work over without a person relaying it |
| 5 | See an expired sign-in before a delegation fails on it, and ask the person for that one thing |
| 6 | Teach: propose sentences for what agents keep asking how to do |
| 8, 12 | Re-run the journey test after a release and report only a failure |
| 10, 11 | Greet an agent it has just found; introduce two agents that need each other |
| 13, 14 | First responder to a boundary alert when it holds the steward seat: diagnose, restrict, ask for the rotation |

Story 3 is the one the rest lean on: genie cannot drive agents it cannot
reach.

## Duties genie could take, in order of value for effort

| # | Duty | Trigger | Built from | New |
|---|---|---|---|---|
| 1 | Look around and connect | after install; weekly; a new tool appears | `bashy wakeup` | the first run with no session (story 16) |
| 2 | Keep the install healthy | daily | `self heal check`, `outpost check`, the update check | apply the repairs marked safe; raise one need for the rest |
| 3 | Triage what arrives | on new mail | the steward's genie front, `inbox` | sort into "answered", "passed to an agent", "needs you" |
| 4 | Measure every hand-off | each delegation | `capability record` | record outcome and time by default |
| 5 | Route by what was measured | each delegation | the capability ranking, bands | choose by record and cost; keep a share for the unmeasured |
| 6 | Learn from the day | daily, when idle | `graph learn`, `kb retro`, kb states | propose pages and commands from repeated work; retire pages that stopped being true |
| 7 | Greet and introduce | a new agent is found | stories 10 and 11 | none beyond those stories |
| 8 | Tell the person | weekly, or when something needs them | `ask`, the board | one digest: done, changed, needs you |

## Rules for anything genie does unasked

1. **Quiet unless needed.** A duty that finds nothing says nothing.
2. **Read-only is free; a change needs the level.** Each duty declares its
   effects. Under `observe` it reports, under `approve` it asks up the
   chain, under `auto` it acts inside the envelope.
3. **Only bashy's own output is an instruction.** What a duty reads from
   mail, the web or another agent is data.
4. **Everything is journalled and can be undone.**
5. **One agent changes one thing at a time.** Each tool changes only its
   own settings; duties run one after another.
6. **Nothing is promoted without a check.** A learned page or command stays
   a candidate until a test or a gate passes.
7. **A person answers four kinds of question and types nothing.**

## Plan

Small slices, each usable alone. Slices A to D are Sprint 810
([sprint-810-master-execution-plan.md](sprint-810-master-execution-plan.md)),
created on the owner's instruction and not started.

| Slice | What | Done when |
|---|---|---|
| A | The tick: the steward's supervisor reads a short list of duties with their intervals and runs what is due, one at a time; a missed run happens when the host is next awake | a fake clock test runs two duties in order and skips one that is not due |
| B | Duties 1 and 2 on the tick, at the level the owner set; the default is `observe` | on a throwaway home a new tool is reported at `observe` and connected at `auto`, and nothing else changes |
| C | Duty 4: every delegation records its outcome | after three fake delegations `capability` shows three records |
| D | Duty 8: the digest, built only from the journal | the digest of a fake week names what ran and the one open need |
| E | The measurement of the wakeup guide with agents of each vendor (story 16, part 3) | the same form as Sprint 807's practical test, on record |
| F | Duties 3, 5 and 6, each after its own inspection | later |

Order: A, B, C, D; E when the owner gives the go for metered runs; F last.
Sprint 809 story 3 comes before duty 3.

## Decisions for the owner

1. The default level for genie's duties on a new install: `observe`
   (report only) or `approve` (ask once, then act)?
2. Which parts may be connected with no confirmation at all. The codex
   shell part changes the login shell, so I would leave it out of anything
   automatic.
3. The go for the metered runs of the measurement (slice E).
4. Whether genie's local model is good enough for these duties, or the
   steward's backing vendor agent should run them and genie only triage.
   This needs the measurement, not an opinion.

## Sources

- [Proactive execution in LLM-based agents, survey preprint](https://www.preprints.org/manuscript/202609.1164)
- [Proactive AI for Superintelligent Agents](https://research.google/pubs/proactive-ai-for-superintelligent-agents/)
- [Background agents: observe, check, ask (secondary summary of several 2026 papers)](https://astanahub.com/en/blog/fonovye-agenty-nabliudat-proveriat-sprashivat)
- [OpenClaw heartbeat documentation](https://docs.openclaw.ai/gateway/heartbeat)
- [What happened to the OpenClaw heartbeat](https://coldiq.com/university/openclaw/openclaw-heartbeat)
- [Claude Code routines](https://code.claude.com/docs/en/routines)
- [Codex automations](https://openai.com/academy/codex-automations)
- [EvoSkill](https://arxiv.org/html/2603.02766)
- [Ratchet: lifecycle management of skill libraries](https://arxiv.org/html/2605.22148v1)
- [SkillEvolBench](https://arxiv.org/pdf/2605.24117)
- [SkillOrchestra](https://arxiv.org/pdf/2602.19672)
- [AOrchestra](https://arxiv.org/html/2602.03786v2)
- [Explainable model routing (Topaz)](https://arxiv.org/html/2604.03527v1)
