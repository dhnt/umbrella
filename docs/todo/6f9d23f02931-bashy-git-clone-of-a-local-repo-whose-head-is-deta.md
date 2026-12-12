---
id: 6f9d23f02931
kind: bug
title: 'bashy git clone of a local repo whose HEAD is detached fails: ''clone failed: max. recursion level reached'''
seq: 4191
status: todo
priority: p1
labels:
    - yoke
    - git
created: 2026-12-12T16:10:19.271499Z
sprint: 847
sprint_id: 11c7a64d-b824-508e-9e0c-bfde8db7e5e7
sprint_title: 'Inherited test failures: bash Bash# Go-interop suite and bashy pre-existing reds, all green'
---

Reproduced on the dev box: a repo made by host git, two commits, checkout --detach HEAD~1; bashy git clone --quiet SRC DST -> 'clone failed: max. recursion level reached' (rc=1). The same repo on a branch clones fine. Found in the rc.52 dist (Sprint 838/227): dist.py clones each pinned source checkout (detached at its commit) inside the build image. GNU git clones a detached-HEAD repo and checks out that commit. Fix in yoke git (clone / the in-process file transport's HEAD advertisement); test with a detached-HEAD source. rc.52's dist works around it by putting the sources on a local branch.
