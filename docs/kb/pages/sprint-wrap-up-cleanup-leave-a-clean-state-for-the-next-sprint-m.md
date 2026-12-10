---
id: 01a260cb-4e17-797d-8427-4c6ffe346fc2
seq: 40
form: page
type: runbook
title: 'Sprint wrap-up cleanup: leave a clean state for the next sprint managers'
description: 'WHEN a sprint manager wraps up, or the owner asks to clean up sprints and leftovers from other managers: close or hand off sprints, carry open stories to a follow-up sprint, salvage then remove weave workspaces and branches, withdraw stale owner-queue requests without deciding, prune claims, clear temp files on the dev box and gate host, stop orphan clocks and watchers, and report one complete list'
tags:
    - sprint
    - cleanup
    - handoff
    - weave
    - runbook
status: candidate
evidence: '2026-12-10 wrap-up of Sprints 813/819/820/822 (rc.49): 16 GB weave cache, 87 session scratch dirs, ~290 /tmp files, 14 stale approvals, 5 salvaged runs, 52 GB + 19 GB on the gate host'
source:
    tool: claude-opus5.5-s813
created: "2026-12-10T16:31:06Z"
---

Run this when a sprint manager wraps up (sprints closed or handed off) or when the owner asks for "a clean state for the next managers". The goal: nothing running that nobody owns, nothing pending that nobody will answer, no workspace or branch that hides unmerged work, no stale files filling the dev box or the gate host, and every open thread written down where the next manager looks first.

Three rules hold throughout:

- **Preserve before you delete.** Unmerged commits go to a `refs/salvage/<name>` ref (or the weave salvage ref) first; only then is a workspace or branch removed. Nothing that exists nowhere else is lost.
- **Never decide on the owner's behalf.** Withdraw stale requests; do not allow or deny them.
- **Leave active work alone.** Run `ListAgents` and `bashy sprint status` first. A session that is still running owns its sprint, branches, approvals and temp files: ask it (cross-session message or `bashy mb`), do not clean for it. Once it has exited and its sprint is ended, its leftovers are yours to clean.

## 1. Sprints: close, carry over, hand off

1. For each sprint you conduct, check `bashy sprint show N` (stories, goals, `UNCOVERED`, linked runs).
2. **Close** a sprint whose remaining stories moved elsewhere: create the follow-up first (`bashy sprint add "<title>" --primary-goal ... --acceptance ... --spec <story or doc> --epic ...`), move each open story or todo with `bashy todo edit <id> --sprint <new>`, then `bashy sprint end N --note "<what shipped, what moved where, open decisions>"`.
   - Before moving a todo, check that another sprint does not already own it (`bashy sprint status` lists backlog sprints such as a "red mains" sprint). Move it to its natural home, not the newest card.
   - A gate-required goal item needs `bashy sprint goal evidence N <goal> -m "<gate result>"` before the sprint reads complete.
3. **Leave open with a handoff:** `bashy sprint handoff N -m "<brief>"` records the continuity brief and releases the lease; it works without holding the lease. (`sprint checkpoint` needs the lease; `sprint take` may refuse and ask a person, so prefer `handoff`.) A good brief has STATE, per-item results with evidence paths and commits, BLOCKERS with owners, NEXT steps in order, and the owner decisions still open.
4. **Stop orphan clocks:** `bashy sprint status` lists "RUNNING, NO LIVE CONDUCTOR". `bashy sprint stop N --note ...` closes the time box but keeps the card open. If stop refuses with "linked run #K is absent from its weave queue", remove the dead link with `bashy sprint unlink N --repo <queue name as shown in sprint show, e.g. dhnt-docs> --task K` and stop again. Leave a long-running program's clock that still has time and an owner.
5. Commit every todo-store change by pathspec (`git add -- <files>`; never `git add -A` in a shared checkout), with an `Adhoc:` trailer or the story trailers, then pull --rebase and push.

## 2. Weave runs and workspaces

1. In every repo with a queue: `bashy weave list` (shows live runs, `SALVAGEABLE` ids, terminal items holding workspaces).
2. For each salvageable or abandoned run, check whether its commits already reached the base branch: compare `git patch-id --stable` of the run's commits with the base branch's recent commits (a cherry-pick with resolved conflicts changes the hash, so `git cherry` alone is not proof).
3. `bashy weave prune --force` (preview), then `bashy weave prune --force --apply`: it imports each unmerged tip to `refs/salvage/abandoned-<n>` before removing the workspace. `bashy weave abandon <n> --force --yes` does the same for one run.
4. A workspace with no run ("unclaimed workspace ... uncommitted changes") is refused by prune. Inspect it: if every local commit is on the base branch and the only change is generated (for example the KB.md hint block), remove it by hand; otherwise save the diff to a salvage ref first.
5. Shared build cache of the weave runs (`$BASHY_HOME/weave/.go-build-cache`, can reach tens of GB): when no weave run is live, post on `bashy mb` first, then `GOCACHE=<that dir> go clean -cache`. Never touch the Go module cache.

## 3. Git: worktrees and local branches

1. In every repo (umbrella, each submodule, private repos): `git worktree list`. Remove your own temporary worktrees after confirming their branch is pushed or an ancestor of the default branch; `git worktree prune`.
2. Local branches: delete those that are ancestors of the origin default branch (`git branch --merged origin/<default>`), skipping any branch checked out in a worktree.
3. A branch with unique commits: `git update-ref refs/salvage/<name> <branch>` then `git branch -D <branch>`. Report it.
4. Remote topic branches you created: delete (`git push origin --delete <branch>`) only after confirming their files are identical on the default branch (`git diff --quiet origin/<branch> origin/main -- <files>`).
5. Fast-forward shared checkouts that are behind (`git merge --ff-only origin/<default>`) only when clean. Then check the umbrella gitlinks against each submodule's origin head and commit a `sync:` pin bump if any moved.

## 4. Owner queue, claims, inbox

1. `bashy approve list --json`: classify each pending request by `requester` (argv, cwd, principal, created). Requests created by test binaries (`*.test`, cwd under a temp `Test...` dir) or by smoke scripts in scratch dirs are leftovers: withdraw them with `bashy approve forget <id>` (records no decision). A request from a test binary means a test leaks into the real store: file a todo.
2. Keep real owner decisions (for example a publication go); list them in the report.
3. `bashy claim list`; `bashy claim prune --apply` removes lapsed claims; `bashy claim prune --stories-closed --apply` removes leftovers of closed stories. Release your own held claims (`bashy claim release --kind host <name>`).
4. Read `bashy inbox`; anything addressed to you that needs action goes into a todo or the handoff, not just "read".

## 5. Temp files on the dev box

1. Claude session scratch (`$TMPDIR/claude-<uid>/<project>/<session-id>/`): remove directories of sessions that are no longer running, after checking that no git worktree is registered inside them (`git worktree list` in every repo). Keep your own until the end.
2. `/tmp` (macOS `/private/tmp`): remove only entries you own, older than about two hours, not sockets, not held open (`lsof +D`), and not system or VM paths (`lima*`, the Claude socket dir, `com.apple*`, the codex/opencode daemon dirs). Build `find` and `lsof` lists first, review the list, then delete.
3. Large copies of release assets in scratch are safe to delete once the release is published (their hashes are in the release and the git notes).
4. Check `df -h /` before and after; record the numbers.

## 6. The gate host

1. Long deletes over the outpost ssh route: a `setsid nohup ... & disown` launched through `outpost ssh exec ... wsl.exe` may not survive the session; run cleanup in the foreground with a long timeout, or as a background task on your side, and verify with `df`.
2. Release and test scratch (`/srv/sNNN-*`, one-off `*.sh`/`*.nohup`/`*.log`, `/root/*` loose files, old `rcNN*`, `bashy-buildNN*`, `release-vX.Y.Z` dirs of shipped releases): delete. KEEP evidence directories that an open story references, the latest venue scripts a story names as its recipe, release-skill venues (the cloudbox release checkout and hub mirror), toolchains, e2e caches, evidence-* dirs, and anything not release work.
3. The Windows-side transfer folder (`%LOCALAPPDATA%\outpost` on the Windows gate host) is ALSO that host's outpost install dir: delete transfer artifacts (bundles, tarballs, scripts, outputs, copied licensed archives) and old subdirectories, but keep every `*.exe` and `*.exe.*` upgrade backup and the user's own folders. Afterwards check that the installed `bashy.exe --version` still runs.
4. `podman container prune -f` and `podman image prune -f` (dangling only). Keep tagged images an open story needs (for example a test base image).
5. Release credentials live on the gate host (`/root/.dhnt-publish`): never delete them as "temp".

## 7. Cloud and background work

1. List droplets on the ephemeral cloud account; delete only droplets you created, by ID, after their evidence is retrieved. Never touch a protected long-lived droplet named in the private harness notes.
2. Stop your own background watchers (a poll loop on a retired droplet that treats ssh failure as "still running" never ends on its own).

## 8. Write it down and report

1. Durable facts the next manager needs (a moved credential, a new venue recipe) go into the kb or the story, not only the chat.
2. Report one complete list: sprints (ended, carried, handed off, clocks), weave, branches, owner queue, claims, temp files with disk before/after, gate host, cloud, and the owner decisions still open.
