# Sprint 849: the dev box is set up like every bashy user

Owner, 2026-12-12: "we should set up the dev [box] the way bashy will be
shaped after release for every bashy user. since bashy is designed to shape
another app while at the same time shape itself too. we could [use] 'bashy
today' and all its related sub apps as the 'app' to be shaped and by default
it is set up that - so every bashy user could have their own version of
'today'."

Runs after rc.52 (Sprint 838) and the Sprint 227 MVP. Sprint 227's last story
(fdee0e6a2b16) is the bridge: a clean checkout at the bashy-managed location
passes the contained self-build gate.

## Goal

This dev box works the way a released bashy sets up every user:

- **The layout is bashy's.** The stack and today live where bashy puts them,
  not in a hand-made tree under `~/projects`. Sources use the full path,
  host included, like Go module paths (owner, 2026-12-12):
  `$BASHY_HOME/src/github.com/dhnt/bashy`, `.../github.com/qiangli/bashy`;
  a repo with no remote goes to `$BASHY_HOME/src/local/<name>`. Shaped apps
  stay under `$BASHY_HOME/shape/<app>`.
- **today is the default shaped app.** today and the apps it opens are
  registered as shapeable at install. Every user shapes their own version;
  another user keeps the upstream one, or adopts an offered version.
- **bashy shapes itself by the same route.** A change to bashy is a shaped
  copy and an agent PR to dhnt/bashy through the Sprint 845 PR lane.

## Today (what exists)

- `bashy src fetch [repo]` pins `$BASHY_HOME/src/<repo>` at the release
  commit; `src history/preview/name/restore/undo/offer/adopt` manage a
  principal's versions.
- This dev box already has `~/.bashy/src/{bashy,yoke,today,...}` and
  `~/.bashy/shape/{board,dhnt-site}`.
- Sprint 845 delivered starter lineage, `shape push --to fork`, the PR
  evaluation lane, post-merge auto-revert, and `src fetch NAME --from URL`.
- The working copy of dhnt/bashy is `~/projects/poc/umbrella`; other agents'
  sessions, weave workspaces and notes point at it.

## Stories

1. **Layout.** `bashy src` uses `<host>/<org>/<repo>` paths; the stack
   (dhnt/bashy with its submodules) and today land there with no manual
   step. This covers `src fetch/show/status`, the adapter lookup (today
   `~/.bashy/src/bashy`), the `srcModulePins` record and `bashy self
   refresh-src`. Existing flat checkouts move on first use when clean; one
   with uncommitted changes stays, with the reason printed.
2. **today shapeable by default.** At install, today and the apps it opens
   are registered as shapeable. A user's shaped today (wish, verify,
   approve, undo) stays theirs, and a second user keeps the upstream one.
   Proved with the sandbox fakes (no live human).
3. **Self-shaping on the dev box.** One real small change to bashy goes
   through the route: shape a copy, agent PR to dhnt/bashy, PR lane, merge.
4. **Migrate the dev box.** Agents, weave, hooks, CLAUDE.md and docs point
   at the new layout. Retire `~/projects/poc/umbrella` only after every
   branch, stash and worktree in it is proven pushed or integrated
   (mechanical cleanup rule); leave anything unique and report it.

## Acceptance

A fresh install of the released bashy, on the dev box and on one clean QA
host, meets stories 1-3 with no manual step. Story 4 is done on the dev box.
No hosted deploy per sprint.

## Non-goals

No new shaping features: this sprint uses what Sprints 845 and 828-831
ship. No change to how other apps are shaped.

## Risks

- Other agents work in the old tree: coordinate (claims, `bashy mb`) before
  switching paths, and keep the old tree until the move is proven.
- Moving existing flat checkouts touches every install: the move must be
  safe (clean trees only) and loud about what it leaves.
- `$BASHY_HOME` is a hidden directory. That is fine for agents, which do
  the work, but docs should name the path once.
