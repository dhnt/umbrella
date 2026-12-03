---
id: 2c5d8c2444c5
kind: task
title: 'K9a (bashy): outpost check must detect the real-session cases (other-user outposts, shadowing copies, stale records, old builds, target-user service install)'
seq: 3448
status: done
priority: p0
created: 2026-12-02T08:45:02.876568Z
assignee: claude-opus5.5-s778
sprint: 778
sprint_id: 3c04791c-d277-548f-b96d-58978ee07db5
sprint_title: 'Critical carry-over from 770/771: share apps (A/O/C), outpost install/upgrade for the always-on steward, module-proxy integrity'
closed: 2026-12-03T08:17:48.979312Z
closed_by: claude-opus5.5-s778
---

## Acceptance (each is a test that must pass; parent K9 f2140f6c has the field evidence)

Start from bashy branch `s770-k9-outpost-check` (examples/outpost-check exists). `bashy outpost check --json`
(schema bashy-outpost-check-v1) must, with tests on fakes for Windows, macOS and Linux:
1. List EVERY outpost process on the machine with OS user, version, pairing name and the admin port it
   holds; when two exist, the one next step names which to keep (the paired/serving one) and the exact
   command to stop and remove the other. Test: two fake processes under two users, one holding 17777.
2. Detect any other bashy/outpost earlier on PATH (Windows: also C:\Windows\System32) and give the exact
   admin command to remove it. Test: a shadowing copy.
3. Old builds: never call flags an old outpost lacks; when `doctor --json` is unknown, fall back to
   `status`/`version` text and report "too old: upgrade" first. Test: a fake rc.15 that rejects --json.
4. Stale host records: a paired host not seen for over 7 days is reported "not seen since DATE, probably
   uninstalled" with the removal step. Test: fake hosts list.
5. Service install across users: when the outpost boot service belongs to another OS user, or the last
   install failed with access denied, the next step says "run `outpost service install` as USER" (not as
   the current user). Test: fake task owner.
Delivery note lists each case with its test name. No other scope.
