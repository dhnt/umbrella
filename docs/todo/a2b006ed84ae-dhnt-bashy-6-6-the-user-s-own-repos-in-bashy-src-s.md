---
id: a2b006ed84ae
kind: feature
title: 'dhnt/bashy 6/6: the user''s own repos in bashy src (src fetch NAME --from URL), marked private; cloudbox shaped as $BASHY_HOME/src/cloudbox'
seq: 4133
status: done
priority: p1
labels:
    - src
    - shapeware
created: 2026-12-12T02:09:58.478521Z
assignee: claude-fable5.2
sprint: 845
sprint_id: 59d54cbd-44d3-5c99-815b-5d98839f51fa
sprint_title: 'dhnt/bashy: rename the umbrella and set bashy up for software shaping (one contribution route for everyone)'
closed: 2026-12-12T02:41:46.836953Z
closed_by: claude-opus5.5-s845
---

Owner decision 2026-12-11: every user app lives in $BASHY_HOME/src/<name> as a bashy src tree (pristine = upstream, local = the user's shaping); custom/ in the bashy repo is the adapter mechanism and holds no apps. Gap verified at source: src fetch refuses anything outside the OSS allowlist (yoke/pkg/src/repos.go), by design. Change, smallest form: a --from URL flag on src fetch (no new verb) records a user-declared repo; pristine = its default-branch tip fetched with the user's own git credentials; src upgrade moves it. The record marks it private: shape push (story 4) refuses it as a source for a dhnt/bashy PR, and any PR, todo or issue filed from a private tree is restated generically and scrubbed with the user's .scrub-patterns.local. Names that collide with a shipped app or an OSS sibling are refused with cause and fix. Acceptance on the gate host with a fake private remote: fetch, branch, local src pr with --test, upgrade after the remote moves (local diff kept, then emptied once upstream has it), and a refused propose-upstream naming the private source. Pilot: cloudbox as $BASHY_HOME/src/cloudbox.

Design decision (owner, 2026-12-11): a real clone, never a symlink or a git worktree.
- `src fetch NAME --from SRC`: SRC is a URL or a local checkout. A local checkout only seeds the clone (no network); the tree's upstream remote is then set to the real remote (the local checkout's own upstream, or `--upstream URL`), and `src upgrade` fetches from it. The user's own checkout is a convenience, never a dependency.
- bashy owns the tree: its own pristine and local branches, remotes, hooks and config. No push remote to any public fork (the disconnect rule). The bashy home stays self-contained and portable.
- Rejected: symlinks (Windows privilege; upgrade/revert/prune would act on the user's working repo; backup and containment tools follow or skip links unpredictably). Worktrees (saves only history disk, ~330 MB for cloudbox; ties bashy's tree to the user's clone; shares push remotes, hooks and config, so a `git push --all` from a fork checkout could publish shaping branches; absolute paths break a moved bashy home). Revisit a worktree opt-in only if a real app's history grows to several GB.
- Measured 2026-12-11: cloudbox history 330 MB packed, tracked files 25 MB.
