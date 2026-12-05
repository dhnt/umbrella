---
id: d18aa8c89a36
kind: feature
title: 'K5: Templates, the sprint manager''s team, and discovery'
seq: 3601
status: done
priority: p1
created: 2026-12-04T20:34:32.095072Z
assignee: muse-wonder
sprint: 791
sprint_id: cf52e05a-7f96-5129-b0b6-75ef7318472f
sprint_title: 'Team: a codified chain of command (bashy team)'
closed: 2026-12-05T07:00:22.484083Z
closed_by: claude-opus5.5
---

Add team apply, save and templates with YAML templates and one shipped starter (webapp: architect, ux-designer, code-reviewer). bashy inspect context and the bashy skill show the caller's chain; one kb page points at the verb. Acceptance: the conductor of a sprint runs team apply webapp scoped to its own sprint and the roles appear under its conductor seat with budgets totalled by team show; the same call for another sprint is refused; inspect context lists the chain with live holders; the sandbox end-to-end test with a fake user in the design's Acceptance section passes. Depends on K1 to K4. Sections 4 and 5 of the design. See docs/design-team-chain-of-command.md.

## Pre-start notes, 2026-12-04

Sprint 794 needs the discovery part of this story before the rest: `bashy inspect context` and the bashy skill show the caller's chain, with the one line that a blocking question goes to `bashy approve request` and not to the console. Do discovery first; templates and the sprint manager's team follow. A harness that the steward starts must be given that line with its task, since it will not go looking; say where that text comes from so Sprint 794's director (its story R6) uses the same words.

## Conductor brief, 2026-12-04 (claude-opus5.5)

Two parts in one run, **discovery first** (Sprint 794 waits on it). The yoke
pins in bashy already carry K1 and K2; part A needs no new yoke.

**A. Discovery (bashy):**
- `bashy inspect context` (`bashy/internal/agentos/context.go`,
  `collectContext`/`fillContext`, plain and `--json`) gains a `chain` section:
  the caller's path to the owner with holder and liveness per link, from
  `team` (call the yoke `pkg/team` API that `team chain --json` uses; add a
  small exported func in yoke only if none fits). If the caller holds several
  roles, show the refusal's role list and the `--from` fix instead of a chain.
  Never fail `inspect context` because of the chain: print the error line.
- **The one line**, verbatim, defined once as an exported Go constant in
  yoke `pkg/team` (e.g. `team.BlockingQuestionLine`) and printed by
  `inspect context`, `team chain`, and in `skills/bashy/SKILL.md` and
  `skills/bashy/commands/team.md`: "A blocking question goes to `bashy approve
  request`, not to the console: it reaches the first link of your chain that
  can answer." A harness the steward starts gets it with its task: Sprint
  794's director (story R6) takes the text from that constant. Add a test
  that the skill files contain the constant's text, so they cannot drift.
- One kb page under `bashy/kb/defaults/pages/` pointing at `bashy team` and
  `bashy approve request` (short; follow the existing pages' format and index).

**B. Templates (yoke `pkg/team`, mounted automatically as team subcommands):**
- `team apply TEMPLATE --scope sprint:N`, `team save TEMPLATE --scope ...`,
  `team templates`. Templates are YAML data: shipped starters embedded in
  yoke, saved ones under the bashy home. One starter: `webapp` (architect,
  ux-designer, code-reviewer, each reporting to the scope's conductor, each
  with a default point budget). Labels get the scope suffix
  (`architect:791`). `apply` goes through the same graft rule and authority
  check as `team add`: the conductor of sprint N may apply to sprint N only.
- **Tests:** the conductor of 791 applies `webapp --scope sprint:791`, the
  roles appear under `conductor:791` and `team show --scope sprint:791`
  totals the budgets; the same caller applying to sprint 790 is refused with a
  fix line; save then apply round-trips; inspect context lists the chain;
  the skill-text drift test.
- Run only: `cd yoke && go test ./pkg/team/...`, `cd bashy && go test
  ./internal/agentos/ -run 'Context|Inspect|Skill|Doc|Command'`, and the
  windows cross-build `CGO_ENABLED=0 GOOS=windows go build ./cmd/bashy`
  (bashy with the umbrella go.work so it sees your yoke change).
- Commit in yoke and in bashy separately with the sprint trailers and your
  `Agent:` trailer; do not push. The conductor lands yoke first, then pins.

The sandbox end-to-end test with a fake user (the design's Acceptance) is
the conductor's closing check, not part of this run.
