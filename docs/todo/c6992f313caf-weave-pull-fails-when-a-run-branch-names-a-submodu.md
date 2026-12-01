---
id: c6992f313caf
kind: bug
title: weave pull fails when a run branch names a submodule commit that was rebased before push ('not our ref')
seq: 3390
status: todo
priority: p2
labels:
    - weave
created: 2026-12-01T01:53:09.069352Z
---

Found in Sprint 762 (2026-12-01): runs #52 and #59 committed umbrella gitlinks to local producer commits, then rebased and pushed the producers under new shas. weave pull fetched the old gitlink shas and failed with 'upload-pack: not our ref'. Merged by hand with submodule.recurse=false and gitlinks set to the pushed shas. Expected: pull resolves gitlinks at the branch tip only, or the worker is told to re-pin after a rebase.
