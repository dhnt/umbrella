---
id: be47d9ce69bb
kind: feature
title: 'Weave worker parked on a dialog or looping: restart once, then escalate'
seq: 4020
status: todo
priority: p2
labels:
    - weave
created: 2026-12-10T19:49:05.741382Z
---

Source: study of github.com/agentvivekkumar/dontbemichael, 2026-12-10 (src/main/breaker.ts, turnCap.ts, silentWatch.ts and the stuck-on-prompt handling in src/main/hooks.ts in that repository).

What it does there: a session stopped on a permission prompt or dialog gets one automatic resume-restart per 30 minutes, confirmed by a session start within 60 seconds; if it is stuck again inside that window the manager moves the work and asks the person a plain question. Loop signals, each with a recorded false positive: the same tool call 8 times in a row, keyed by a hash of the full input (a key of the first 200 characters treated nine different commands as one); a token cap that counts work tokens only (cache reads were 98.6 to 99.2 percent of the count when workers were cut off minutes in); no progress for two beats; all exempt during compaction and after the machine slept. The response is a ladder, one level per beat: steer, hold for the manager's go, stop.

Why here: worker deaths and sessions parked on dialogs recur in sprint conducting, and sprints are built to run unattended. docs/autonomy-design.md section 4.3 lists safe-stop causes; the budget is wall time and step count today.

First step: verify the gap before any build. Inspect yoke pkg/weave/weave_autopilot.go and weave_throttle.go: what detects a parked or looping worker now, and what the runner does about it.

Smallest change: restart-then-escalate for a parked session; the repeated-call signal as one more safe-stop cause.
