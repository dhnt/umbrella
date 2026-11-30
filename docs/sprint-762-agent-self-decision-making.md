# Sprint 762: agent self-decision-making

Status: backlog, filed 2026-11-30; owner review before start.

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

## Stories

| Story | What |
|---|---|
| D0 (bug a67c0b9385bb) | The local OTel collector has not started since about 2026-11-22; root cause first |
| D1 who to ask (db0e7252) | Route each question to the cheapest source that surely has the answer; refuse to send a person a question that fails the asking rule, with a logged override |
| D2 decision events | Keep approval questions with their answers; emit usage-limit switch events and guard allow/deny/override events; link outcomes and reversals back |
| D3 answers become rules | After a person answers, offer the answer back as a rule in the right place |
| D4 decision inventory | A public kb page listing the kinds of decisions agents meet, who decides each, and the rule or source that lets an agent decide alone |

## Relation to Sprint 760 (bashy x nanopipe)

Sprint 760 keeps the learning side: N3 (typed local decisions behind one
`bashy decide` route, widened 2026-11-30 to the full inventory), N5 (the
opt-in training-data schema, which now lists the recorded-data gaps) and N7
(train, gate, promote and roll back a local decider). This sprint delivers
the rules and the records those stories need; it does not wait for nanopipe.

## Non-goals

No new core Go verbs (Bash# custom commands only); no change to who holds
authority (guards stay authoritative, every guard keeps a logged override);
no training runs; no data leaves the machine.

Rules: bashy is all you need; start every story on current heads; root cause
before any fix (CLAUDE.md). Public repo: no host names, addresses, home
paths, personal names, account ids or credentials.
