---
id: 6dc4bb61e571
kind: bug
title: bashy git front door drops ls-remote switches (--heads, --tags, --exit-code) and the next token before yoke sees them
seq: 4014
status: done
priority: p0
labels:
    - git
    - applet
created: 2026-12-10T18:40:11.287011Z
assignee: claude-opus5.5-s832
sprint: 832
sprint_id: 4225137f-3c67-57cd-a679-1699688b4076
sprint_title: Fix all known bugs and cut bashy/outpost rc.50 + cloudbox train (no features)
closed: 2026-12-10T19:18:49.116738Z
closed_by: claude-opus5.5-s832
---

Found 2026-12-10 by Sprint 832 yoke run #81 (0e3b6769 git ls-remote). After yoke serves 'git ls-remote URL [REF...]' natively, the bashy CLI still refuses 'bashy git ls-remote --heads file:///x refs/heads/main' (and --exit-code): the error names 'git ls-remote refs/heads/main', so both the switch and the URL were dropped. Cause (per the worker): internal/agentos/git.go routes ls-remote through the root Cobra command with the unknown-flags whitelist; pflag discards an unknown switch and its next positional token. Expected: the git verb's arguments pass through to yoke intact. Tests: --heads, --tags, --exit-code (exit 2 when nothing matches) through bashy and through Bash#. Agents-are-the-customer rule: p0.
