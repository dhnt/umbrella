---
id: 74e500777fa5
kind: spike
title: 'N6: outpost ambience loop - each outpost learns its surroundings and adapts skills (design spike)'
seq: 905
status: todo
priority: p2
labels:
    - bashy
    - outpost
    - nanopipe
created: 2026-11-30T04:28:18.252501Z
---

Owner vision (2026-11-29): training and conversion are an ongoing activity specific to each outpost and its view of its surroundings, so over time bashy is aware of its environment, like a person whose relationship to the outside world is their own. Illustration: host A cannot reach B over ssh while B can reach A, so the same skill needs a different connection on each side.

Design, per outpost, local by default:
1. Ambience facts: observed, not configured. Directional reachability (who can reach whom, by which route: ssh, relay, mesh), tools and versions present, OS, permissions, quotas, recurring failures. Sources: bashy OTel traces and logs, skill-run outcomes, sandbox results, guard decisions. Each fact carries when it was seen and how it was observed, and expires unless re-observed.
2. Skill choice: the skill selector (nanopipe Sprint 761 K3) ranks catalog skills for a task, and the ambience facts add context to the question (example: "A cannot reach B by ssh" demotes skills that assume it).
3. Skill adaptation: when a skill fails for a local reason, the small converter model (nanopipe Sprint 761 K5) proposes a local variant (example: reverse the connection, go through a relay). A variant is a proposal. It is checked by --check and the sandbox, then by a dry-run probe in the real environment under the guard. It is used only after that passes, with an explicit, logged override, and it never widens access silently. Variants are kept per outpost, beside the shared skill.
4. Local learning: decider calibration refit from local outcomes (cheap), and optional LoRA updates where the host has the hardware. Nothing leaves the outpost unless the owner opts in, and only scrubbed rows (N5).

Output: a design note covering the fact schema, the observation sources (which OTel signals exist today), where variants live, the guard and consent path, and a first MVP story (suggested: directional reachability facts from ssh/relay outcomes, plus one adapted connect skill). Depends on: N3, N5; nanopipe Sprint 761 K3 and K5 for the learned parts (rules-only MVP possible first).

Rules: bashy is all you need; guards keep an explicit, logged override; private facts (host names, addresses) never enter a public repo or a shared corpus. Commit trailers Sprint: #760, Story: #<seq>, Story-ID: <id>, Agent: <your agent name>.

Owner-approved amendment, 2026-11-30 (form s764-c3-amendments, applied as written). Shared contract (Sprint 764 C3; docs/agentic-constructs.md section 5). Skill resolution order, the agentic counterpart of PATH: the outpost's own variant first, then the shared skill, then a newly generated one. A generated skill is a proposal and passes the checks of item 3 before it is used. Once accepted it is kept with a version and is not regenerated on each call.

Taken off Sprint 760 on 2026-11-30 (owner: keep only what Sprint 762 needs). Not cancelled: it stays an open item with no sprint, and nothing in it changed. Sprint 762 does not depend on it. Its skill-adaptation step also lost its supplier when nanopipe Sprint 761 dropped the converter (K5); the facts and the rules-only step stand on their own when this is taken up.
