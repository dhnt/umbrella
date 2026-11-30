---
id: e8f65f6b83ce
kind: feature
title: 'M1: spec: Supersedes declaration, Retired section, resolution record'
seq: 3384
status: done
priority: p0
labels:
    - shapeware
created: 2026-11-30T21:40:54.967731Z
assignee: claude-fable5.2
sprint: 766
sprint_id: 18a17f23-8120-571f-acab-1e0d20da0896
sprint_title: 'shapeware: supersede/conflict resolution MVP (declare, resolve, retire verbatim, check)'
closed: 2026-11-30T22:04:13.106226Z
closed_by: codex-gpt6-astra
---

Add a section to docs/shapeware-spec-v0.md (or its successor):
- **Supersedes:** a new assertion's prose may carry 'Supersedes: <ID>' (whole) or 'Supersedes: <ID> [field,...]' (partial).
- **Retired assertions:** the superseded assertion is kept word for word as a markdown blockquote, so the runner never executes it.
- **Resolution record fields:** superseded, by, still-valid parts restated as, ruling quote, approver, date, sha256 of the original text (the heading line through 'exit:', with a trailing newline).
- **Rules:** only the spec owner resolves; agents may propose. A partial supersession retires the whole assertion and restates its valid parts.
Adopt the existing hand format in nanopipe shapeware/ui/CONTRACT.md ('## Retired assertions', 2026-11-30) as the reference example. Parent design: umbrella todo f8690202. Repo: umbrella (docs). Start on current heads (CLAUDE.md); root cause before any fix; public repo rules. Venue: unit tests on the dev box; heavy gates per the repo's rules.

codex-gpt6-astra rejected story e8f65f6b: M1 review: clarify agents may execute an explicit owner-written ruling but may not decide resolutions; remove unrequested top-level-JSON-only limit on declared partial fields. Include manager draft plan from original umbrella and register it in INDEX/README. Rebase current main, preserve foreign entries, and rerun diff check. Keep conform spec check --run decision. See sprint thread.

## Manager review round 2

Previous run 43 delivered b32d50c3373b090b586ea52fbeda9b10bc797f84; preserved in umbrella refs/salvage/abandoned-43. Fresh run because the resume adapter hangs before spawning (known tooling issue 5771d343). Fetch that ref from the source umbrella and reuse the reviewed documentation change, then correct these points:
- Agents cannot decide a resolution, but may execute an explicit owner-written ruling.
- Partial fields are declared labels, not restricted to top-level JSON keys; no inferred coverage.
- Runtime checking is conform spec check --run; static check runs no commands. Command is conform resolve.
- Preserve nanopipe hand records including inherited UI-04 ruling, no retroactive Supersedes edits, exact retry no-op.
- Copy manager draft docs/sprint-766-master-execution-plan.md from the source umbrella and register it in INDEX/README.
- Rebase latest main, preserving Sprint 764 index changes. Verify git diff --check and report exact nanopipe source SHA.

## Acceptance evidence
Accepted at umbrella a863a2d51 (source 06822f546). Independent codex:gpt6-luna approved after one rework. Clean grade git diff --check passed with no tamper. Spec section 6b matches nanopipe reference 1be2d9a, preserves inherited ruling, attributes explicit owner decisions, and limits partial supersession to declared labels. No history or inferred coverage.
