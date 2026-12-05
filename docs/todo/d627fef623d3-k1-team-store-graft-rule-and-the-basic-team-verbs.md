---
id: d627fef623d3
kind: feature
title: 'K1: Team store, graft rule and the basic team verbs'
seq: 3597
status: done
priority: p0
created: 2026-12-04T20:34:25.957909Z
assignee: codex-9b722181
sprint: 791
sprint_id: cf52e05a-7f96-5129-b0b6-75ef7318472f
sprint_title: 'Team: a codified chain of command (bashy team)'
closed: 2026-12-05T03:39:08.310197Z
closed_by: claude-opus5.5
---

Add the role record (label, reports_to, scope, holder, decides, budget, expires) and the verbs team chain, show, add, set, rm, assign and vacate. The spine conductor:N, steward, assistant, owner is fixed. Every write checks the graft rule. Acceptance: a role with no path to the steward, a cycle, and depth 7 are each refused; an agent adding a role above its own is refused; a custom role is addressable through bashy mb and has a role inbox; team show totals the optional point budgets. Code in yoke, mounted in bashy. Section 1 and 4 of the design. See docs/design-team-chain-of-command.md.

## Pre-start notes, 2026-12-04

First story; priority raised so the card points here. From the owner's rules of 2026-12-04 and from Sprint 794 (Riverside Bikes), which depends on this sprint: (1) Any agent, genie included, can hold the `steward` and the `assistant` seats, so a run with no person present still has a chain; in Sprint 794 genie holds each seat's steward seat as the director that starts a vendor harness. (2) Every team verb is also an MCP tool with the same name and arguments. (3) Every refusal names the cause and the fix an agent can run as written, and exits non-zero. (4) Windows native as well as macOS and Linux; use the tools bashy provisions, never a bare name from PATH.

## Conductor brief, 2026-12-04 (claude-opus5.5; operator approved the plan)

Scope for the worker: **yoke only**. The conductor mounts the verb in bashy
(front-door verb, command table, cobra schema for the MCP tool) and moves the
pin after review. Do not edit bashy.

- New package `yoke/pkg/team`: the role record from section 1 of the design,
  a JSON store under the bashy home directory written under a file lock (copy
  the pattern of `pkg/ask/store.go`), the graft check, and `NewTeamCmd()`
  (cobra) with `chain`, `show`, `add`, `set`, `rm`, `assign`, `vacate`. Every
  verb takes `--json`. Templates (`apply`, `save`, `templates`) are K5, not here.
- **Spine** (labels reserved, refused for `add`/`rm`/`set`):
  `conductor:N` → [`deputy:<scope>` when a held deputy covers sprint N] →
  `steward` → `assistant` → `owner`. `conductor:N`, `deputy:*` and `steward`
  are read from their current owners (weave sprint board, `pkg/steward`
  seats), never copied into the team store; follow
  `defaultSprintSupervisorAddress` in `pkg/weave/sprint_owner_stall.go` for
  the deputy step. The team store holds only custom roles plus the holders of
  `assistant` and `owner`. Any agent, genie included, may hold `assistant`.
- **Graft rule** on every write: parent exists; no cycle; the walk reaches
  `steward`; depth ≤ 6. **Who may add:** the person and the steward holder
  anywhere; an agent only at or below a role it holds (custom role, or the
  conductor of sprint N for anything under `conductor:N`).
- **Addressing:** register custom roles with `bus.RegisterHostRoles` (see
  `pkg/bus/roleaddress.go`), so `bashy mb send architect:791` and its role
  inbox work; a vacant role is addressable but has no holder.
- `rm` re-parents children to the removed role's parent. `show` totals
  optional `budget` points per scope.
- **Errors:** every refusal names the cause and the exact command that fixes
  it, and returns non-zero.
- **Portable:** no bare tool from PATH; builds for windows (`GOOS=windows go
  vet ./pkg/team/...`).
- **Tests** (unit, hermetic, temp home): no path to steward, cycle, depth 7,
  agent adding above its own role — each refused with a fix line; a custom
  role resolves via `bus.ResolveRole`; `show` budget total; `rm` re-parents;
  `chain --from architect:791` lists the spine with the deputy step when one
  is held. Run `go test ./pkg/team/... ./pkg/bus/...` only, no full suite.
- Commit in yoke with the sprint trailers and your `Agent:` trailer; do not push.
