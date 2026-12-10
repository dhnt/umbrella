---
id: 4fe660980543
kind: requirement
title: 'Triage before escalating: every question is sorted and answered at the lowest level of the chain; a person sees only go/no-go or A/B/C in plain words'
seq: 3933
status: todo
priority: p1
labels:
    - ask
    - chain-of-command
created: 2026-12-10T07:56:24.739371Z
---

Owner requirement, 2026-12-09. Found when an agent's report ended with five questions for the owner: an interval tradeoff, two measurements, a status item and a merge handoff. None was the owner's: one was answered by an existing owner rule (one-minute pickup), three were work, and one was established practice (the release manager merges). A business owner without a CS background could not judge them, and should never have seen them.

Why it matters (owner, 2026-12-09): this triage is what lets the autonomous feedback loop shape bashy tools, all of them shapeable apps, without pulling a person in when there is no need. The owner's outline of the loop (a suggestion; the architecture is the agents' to design):

  request queues (user requests, runtime errors, OTel signals) -> triage, prioritize, plan -> sprint or todo list -> story -> analysis: the question/answer list (below) -> answer and act, or escalate -> repeat.

The process below is the inner step of that loop. It runs on each story and on each question raised while one is worked, so the loop keeps going until a question really needs a person.

The process, built into bashy:
1. Analysis: the agent writes the issues as a list, each item with its question and the agent's answer, if it has one.
   The analysis is recursive (owner, 2026-12-09): a question that cannot be answered yet is broken into smaller questions, and each goes through the same analysis. Recursion stops on each branch when the question has an answer or can be answered (by a precedent, a measurement, research, a peer, or, after the sort below, one level up). A depth or cost budget scaled to the problem keeps it from running away; hitting the budget is itself a reason to escalate.
2. Check each item, cheapest source first: owner rules and past decisions (kb, docs, todos) -> measurement or code -> peer agents (mb) -> the web.
   - Answers rest on facts found now, not on an agent's memory: read the code, measure, look up current practice online, and cite the source.
   - Consult other agents or other models when the problem warrants it: a second opinion on a hard or risky call, or a model that is better at the task.
   - How far to go is itself a judgment call, scaled to the problem's complexity and stakes: a one-line fact needs a lookup, not a survey.
2b. Pick the response by cost and timing, not by perfection (KISS/MVP; time, tokens and money all count). The best solution may not be the right one at the moment. Example: a visitor hits an error in a web app. Unblock them first with a temporary fix or workaround so they can keep working; a full analysis and lifecycle fix that lands later finds a visitor who has already given up. The proper fix follows as its own todo, and the workaround is recorded so it is removed later.
3. Sort each item:
   - answered by a precedent: cite it and continue;
   - technical, or cheap and reversible: the agent decides, records why and how to undo it, and continues;
   - left over (money, customer risk, legal or policy, credentials, outward-facing or irreversible actions): escalate one level (worker -> conductor or release manager -> steward -> assistant -> owner). Each level runs the same sort.
4. Shape check before a question reaches a person: yes/no or at most A/B/C; for each option, in plain words, who notices, what they notice, the cost, and whether it can be undone; one option marked as recommended; a default that applies by a deadline; no internal jargon. A question that fails goes back down with the reason.
5. Every answer, the owner's or an agent's, becomes a kb precedent, so the same question is answered at step 2 next time.
6. Reports end with what was decided and how to undo it, never with open questions.

Placement (recommendation):
- Code, in yoke's pkg/ask, on `bashy ask` and the board's Needs-you: the gate for steps 3 to 5 (precedent lookup, sorting, shape check, routing, recording). It is code because an agent can skip a skill-script, but every escalation passes the gate.
- A Bash# skill-script, shipped in kb defaults: the research for steps 1 and 2, which produces the issue list the gate takes. A list format for the gate's input is part of the work.
- Reuse what exists: `bashy ask`, `bashy approve` (the chain and the never-delegate tags: deploy, security, credentials, money, delete, access) and kb. No new verb unless the review shows one is needed.

Evaluation and plan (2026-12-09): docs/design-autonomous-feedback-loop.md. It maps the loop onto the code, names seven disconnects (the top two: a recurring bug on a closed todo stays closed; decisions are recorded but never read back before asking a person) and orders nine small stories, L1 to L9.

This changes how every agent escalates, so it needs a planned sprint with a written plan; it is not an ad hoc build. The plan starts by mapping the loop's stages onto what already exists (feedback intake and auto-reports, OTel stores, `bashy todo` and `bashy sprint`, weave and foreman, `bashy ask` and `bashy approve`, kb) and builds only the missing links.

Acceptance (sandbox e2e, fake agents and a fake owner):
- a question already answered by a kb precedent never reaches the owner;
- a technical question is decided at the agent level, with the reason and its sources recorded (code, measurement or a cited reference, not memory);
- a user blocked by a runtime error gets a workaround first, and the proper fix is filed as its own follow-up;
- a question for a person that lacks options, a recommendation or a default, or that uses jargon, is refused at the gate with the reason;
- an owner answer becomes a precedent, and asking the same question again is answered without the owner.
