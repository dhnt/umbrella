---
id: e8f65f6b83ce
kind: feature
title: 'M1: spec: Supersedes declaration, Retired section, resolution record'
seq: 3384
status: todo
priority: p0
labels:
    - shapeware
created: 2026-11-30T21:40:54.967731Z
sprint: 766
sprint_id: 18a17f23-8120-571f-acab-1e0d20da0896
sprint_title: 'shapeware: supersede/conflict resolution MVP (declare, resolve, retire verbatim, check)'
---

Add a section to docs/shapeware-spec-v0.md (or its successor):
- **Supersedes:** a new assertion's prose may carry 'Supersedes: <ID>' (whole) or 'Supersedes: <ID> [field,...]' (partial).
- **Retired assertions:** the superseded assertion is kept word for word as a markdown blockquote, so the runner never executes it.
- **Resolution record fields:** superseded, by, still-valid parts restated as, ruling quote, approver, date, sha256 of the original text (the heading line through 'exit:', with a trailing newline).
- **Rules:** only the spec owner resolves; agents may propose. A partial supersession retires the whole assertion and restates its valid parts.
Adopt the existing hand format in nanopipe shapeware/ui/CONTRACT.md ('## Retired assertions', 2026-11-30) as the reference example. Parent design: umbrella todo f8690202. Repo: umbrella (docs). Start on current heads (CLAUDE.md); root cause before any fix; public repo rules. Venue: unit tests on the dev box; heavy gates per the repo's rules.
