---
id: 0e3b6769659c
kind: bug
title: bashy git (pure-Go engine) refuses 'git ls-remote URL REF' inside Bash# scripts
seq: 3770
status: done
priority: p0
labels:
    - yoke
    - git
    - applet
reporter: claude-opus5.5
created: 2026-12-06T17:36:28.201568Z
assignee: claude-opus5.5-s832
sprint: 832
sprint_id: 4225137f-3c67-57cd-a679-1699688b4076
sprint_title: Fix all known bugs and cut bashy/outpost rc.50 + cloudbox train (no features)
closed: 2026-12-10T20:09:16.204857Z
closed_by: claude-opus5.5-s832
---

Agents-are-the-customer rule (owner 2026-12-05): a legitimate command of the real tool refused by the pure-Go engine is p0. Task: a push-to-deploy watcher (Bash# skill-script run with bashy --bashsharp, bashy v1.0.0-rc.47 on Ubuntu 24.04) checks a team's branch with GIT_SSH_COMMAND='ssh -i KEY ...' git ls-remote git@github.com:ORG/REPO.git refs/heads/main. Got: 'git ls-remote ... is not served by the native git engine; retry with --external=true to run it on a host git: git: not supported by the pure-Go implementation'. /usr/bin/git ls-remote with the same key works. Expected: ls-remote served natively (go-git Remote.List over ssh, honoring GIT_SSH_COMMAND or the key) or, when a host git is on PATH, delegated automatically. Unblocked meanwhile by calling /usr/bin/git explicitly in that script. One test per documented form (URL + ref pattern, --heads, --tags, exit code 2 with --exit-code when nothing matches).
