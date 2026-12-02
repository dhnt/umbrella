# Handoff: Sprints 773 and 772 (2026-12-02)

From the Sprint 767 conductor to the next conductor of 773 and 772. Read this, the two sprint cards, and the plan
`plan-chain-of-command-workflow.md` before starting. Hosts are named by role.

## What the two sprints are

- **Sprint 773, the product: the unattended loop.** An issue goes from intake to a live change under the owner's
  autonomy rule with no human step, inside a per-run budget, using only `examples/` (no core change). Works equally well
  for one person with one assistant.
- **Sprint 772, go to market: Tessaro marketplace readiness.** Qualify the gateway and plugin, prove the OpenAI-default
  and Claude-default configurations with an approved reviewer override, prepare plugin packages and partner drafts.

## Already delivered (do not rebuild)

`bashy workflow` (bashy `examples/workflow/`): six starter workflows as data (group-shaping, meeting, hand-off,
share-and-shape, auto-issue-resolution, video-production); `list` / `show` / `init` (the owner's shapeable copy under
`BASHY_HOME/workflows/`); per-run budgets in any unit with a cost catalog of rate chains (`start` / `charge` / `finish` /
`overdue --escalate`, `costs init|show|check`). `bashy showcase` (storyboard to narrated concept video, unlisted
publish). D9 owner autonomy level (`bashy shape autonomy`, typed `shape_autonomy`; widening needs the owner).

## Order of work

| Step | Stories | Notes |
|---|---|---|
| 1 | 773 W1 runner (`a693acfb`), W2 link provisioning (`6449b058`) | the base everything else uses |
| 1 (parallel) | 772 qualify the gateway and plugin (`3f893a2d`) | after Sprint 767 closes (V5 skill parity and the `apps_list` attached-outpost fix land there) |
| 2 | 773 W3 triage (`cb1a247f`), W4 research (`ebdc8f66`), W8 meeting stand-in (`af5373a4`), W6 workflow as a shapeable app (`5966005e`) | independent of each other |
| 2 (parallel) | 773 use-case validations: solo creator release (`3f2fae7f`), consumer receipts and warranty (`6e99651e`) | paper walkthroughs and reshaped owner copies; public sources, no interviews required |
| 3 | 773 W5+W7 auto-issue-resolution end to end (`7f1e8e7b`) | the sprint's e2e, incl. single-person single-tool |
| 3 (parallel) | 772 prove both provider configurations (`56f86d8e`) | per-role provider defaults ARE agents provisioned into links (W2) |
| 4 | 772 plugin packages (`4be54198`), partner drafts (`ed99a654`) | packages and drafts only; submitting is the owner's go |

## Owner rulings that bind this work

- Rod, not fish: one generic chain of command; experts are agents registered with `bashy agent add/rm` and placed in
  links; default experts ship as `examples/` skill-scripts registered by `bashy-defaults`. No core change.
- The person gives requirements and go/no-go only. Sprint closure never depends on a person; live use after go-live
  feeds back through shaping.
- Roles (owner, admin, member, contractor, visitor) are personas with no fixed count; co-owners have equal authority
  (any one decides). One person and one assistant must be enough; several vendors are a feature.
- A step's `actor` is the point of contact: the admin by default, else the owner. Outside systems are reached through
  a registered command whose credentials are bound at registration by secret name; changing credentials is the owner's
  decision.
- Every run has a budget (time, tokens, dollars, any unit); exhausting any dimension escalates once up the chain.
- Meetings: one identity outside (others only see `user-x`); inside, a per-person per-meeting mode off / draft
  (default) / auto / delegate; commitments always come back as a draft; auto-sent messages carry an "(auto)" mark.
- External submissions, publishing and spending are the owner's go, outside sprint closure.

## Reminders (lessons from Sprint 767)

- Start every story on current heads. Workers clone the shared checkout, which can be stale, and their sandboxes have
  no SSH key: put rulings in sprint directives, and have workers refresh siblings from public HTTPS URLs.
- Producer before consumer: a bashy change that needs new yoke lands with the full pin move (bashy root, `custom/`,
  `optional/`, `yoke/` modules; ycode on the same yoke; the genie replace; the source-mount pin in
  `internal/agentos/src_mount.go`). Check with `GOWORK=off` targeted tests, `TestSiblingPinsAgree`,
  `TestSrcPinsMatchLinkedModules` and `go vet ./cmd/bashy` before pushing.
- Before rebasing a worker branch, check `git log --merges BASE..BRANCH`; if the base is already an ancestor,
  fast-forward (a rebase drops merge commits silently).
- Apply card notes as diffs onto origin and grep for conflict markers; merge story status field by field; quote YAML
  values containing `:` or `'`.
- `bashy-defaults.bsh` loops must stay fed by here-strings, never pipes (Windows hangs over 4 KiB; a test enforces it).
- Gate host: implementation and unit tests locally; integration runs on the gate host in the official image; check disk
  first; release windows are announced as sprint directives (no new gate jobs while one is on).
- Keep full output of every run; root cause before any fix; record verdicts by test name.
- Use the kb runbook *pre-validation-checklist-prevent-non-defect-reds-before-release* before any gate run.

## Still with the Sprint 767 conductor (not yours)

Sprint 767 closure (a fix run for the final gate's three reds is in progress), the bashy rc.45 release (Windows defaults
fix), and the umbrella submodule pins that release sets. Do not edit Sprint 767 cards or directives. When the gate host
is free of both, the 767 conductor posts it on the board.
