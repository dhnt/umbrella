---
id: 08aaa70bd6d6
kind: bug
title: weave start cannot restart a failed run whose clone instance is bound to another family
seq: 3716
status: todo
priority: p2
labels:
    - weave
created: 2026-12-05T18:25:42.959046Z
---

Seen 2026-12-05 (umbrella run 254). Run 254 was started with --clone (codex-9b722181-w254) because the agent was busy on another run; the worker finished but the run was marked failed (its commits were in submodules only). Restarting it failed three ways: (1) without changes: 'existing workspace ... is not clean' (staged submodule gitlinks the worker left); (2) with --clone again and without --clone: 'queue write failed: Olive (instance ...) was opened on family single:codex-9b722181-w254@... and the declared configuration is now single:codex-9b722181@...: fleet: an instance's bindings are immutable; open a new instance on the new family and hand off'. The run stays 'allocated' and cannot be restarted or handed off by a shipped command; the workaround was a fresh run (255) from a pushed branch. Also: a run whose work is only in submodule commits of an umbrella workspace is reported failed. Fix needed: weave start --run N on a run whose instance family differs offers or performs the hand-off, and an umbrella run counts submodule commits.

Also seen 2026-12-05 (run 254): `weave abandon 254 --force --yes --disposition superseded` preserved both workspace refs in salvage (refs/salvage/abandoned-254-heads-main, -heads-agent-weave-issue-254) yet refused the teardown ("workspace ref(s) hold commits in neither base nor a salvage ref"), and `weave prune` did not list the workspace; it was removed by hand after verifying both tips equal the salvage refs.
