---
id: 8a58270ce782
kind: bug
title: weave hydration fails with 'not our ref' when the shared checkout's submodule has not fetched a pushed pin
seq: 3720
status: todo
priority: p2
labels:
    - weave
created: 2026-12-05T19:22:56.55535Z
---

Weave builds a run's workspace from the shared umbrella checkout's local submodule clones. When an umbrella pin names a commit that is pushed to the submodule's remote but not yet fetched into the shared checkout's local submodule, hydration fails with "upload-pack: not our ref <sha>". The run never starts; for an umbrella run it is then marked failed.
Seen 2026-12-05: umbrella 578cb5c6 pinned agent-bench 5502b68f (on GitHub main). A fresh umbrella weave run failed until the shared checkout's agent-bench fetched origin main. The same thing happened earlier with outpost in Sprint 794.
Fix in weave hydration: when the local clone lacks the pinned commit, fetch it from the submodule's remote (the URL in .gitmodules) before failing. If it still fails, the error names the cause and the fix (`git -C <submodule> fetch origin <sha>`), per the error rule.
Related: c6992f31 (weave pull and rebased submodule commits), 08aaa70b (restart across clone families; an umbrella run with only submodule commits marked failed).
