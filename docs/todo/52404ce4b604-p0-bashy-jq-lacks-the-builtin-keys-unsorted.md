---
id: 52404ce4b604
kind: task
title: 'p0: bashy jq lacks the builtin keys_unsorted'
seq: 3945
status: todo
created: 2026-12-10T09:27:19.572199Z
---

Seen 2026-12-10 (Sprint 824 S5, show-app --view). bashy jq -n '{b:1,a:2}|keys_unsorted' -> 'jq: compile error: function not defined: keys_unsorted/0'. jq 1.5+ documents keys_unsorted (keys in insertion order). Expected ["b","a"]. Check: a test against jq's documented behaviour (owner rule: legit flag/builtin refused = p0). Workaround used: keys.
