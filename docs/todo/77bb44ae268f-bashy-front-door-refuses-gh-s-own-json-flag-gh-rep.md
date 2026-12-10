---
id: 77bb44ae268f
kind: bug
title: 'bashy front door refuses gh''s own --json flag: ''gh repo view OWNER/REPO --json visibility'' fails with ''bashy: --json unsupported for gh'''
seq: 3747
status: done
priority: p0
labels:
    - applet
    - agents-are-the-customer
created: 2026-12-06T05:25:51.714372Z
assignee: claude-opus5.5-s832
sprint: 832
sprint_id: 4225137f-3c67-57cd-a679-1699688b4076
sprint_title: Fix all known bugs and cut bashy/outpost rc.50 + cloudbox train (no features)
closed: 2026-12-10T19:01:09.863517Z
closed_by: claude-opus5.5-s832
---

Seen 2026-12-05 21:30 PST on the dev box, bashy b48856d, during Sprint 795 live T1 setup. gh documents --json FIELDS (and --jq, --template) on view/list subcommands; bashy's common-options layer treats --json as its own option and refuses it for gh instead of passing it through. Expected: a tool that defines --json itself receives it unchanged. Owner rule (agents are the customer): a legitimate upstream flag refused by bashy is p0. Workaround used: call the real gh binary by path. Test per flag against gh's documented behaviour (repo view --json, pr list --json --jq).
