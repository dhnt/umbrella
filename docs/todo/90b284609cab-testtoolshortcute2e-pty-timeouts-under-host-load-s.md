---
id: 90b284609cab
kind: test
title: 'TestToolShortcutE2E PTY timeouts under host load (Sprint 746): root-cause, make waits load-tolerant'
seq: 873
status: done
priority: p2
labels:
    - test
created: 2026-11-28T21:20:15.402627Z
closed: 2026-11-28T22:04:18.136025Z
---

Seen twice mid-Sprint 746 on the Windows test host's Linux lane while another heavy job ran (bashy internal/agentos/toolshortcut_e2e_test.go:399). Passed when rerun alone at 72365e3e, 5e983886 and a32a1a39, and in the full final run. First recorded as venue (host load). Rule: a harness that fails under realistic load is a test defect (e2e waits must be configurable).

Root cause (2026-11-28, reproduced on the Windows test host's Linux lane at bashy c5b94ec4, with two parallel `go build -a` loops running, load average about 80 on 32 cores). Classified as a TEST DEFECT with two causes:

1. Banner race: 2 of 5 runs failed at line 456 (the --no-yolo leg) with `PTY transcript lacks "chat: "`, and the transcript showed only telemetry lines. The session joins the room, and `chat sessions` lists it, BEFORE it prints its "chat: ... steer <tool> ... id <tool>" banner. Between the two, yoke chat/interact.go opens the instance, binds the inbox, opens the capture log and resolves the binary. The test checked the banner in a snapshot taken the moment the listing appeared, and under load that gap outlasts a poll.
2. Cold-HOME first run: once cause 1 was fixed, 2 of 10 runs failed at line 331 with `bashy chat sessions did not finish within 15s`. That process had already printed "nothing live" and spawned no child that held the pipe. The first bashy run in a fresh HOME unpacks about 100 MB of adapter cache under XDG_CACHE_HOME, with about 1 GB peak RSS. That takes 2.4 s on an idle lane and 3 to 10 s under load, while the first session child unpacks the same cache at the same moment. Later calls take under 1.2 s under load. The fixed 15 s per-call bound on the first poll was too tight.

Fix (bashy 11326b0a, test only, assertions unchanged):
- The banner is now part of the polled session condition.
- A single warm-up `chat sessions` runs alone under its own 90 s deadline.
- Every harness deadline scales by BASHY_E2E_WAIT_SCALE (default 1).

Evidence:
- After the fix, TestToolShortcutE2E passed 10/10 under the same load (51 to 67 s each).
- A full ./internal/agentos run on the lane passed: 2113 PASS, 13 SKIP, 0 FAIL, including TestToolShortcutE2E.
- Umbrella pin: 927e0ea96.
