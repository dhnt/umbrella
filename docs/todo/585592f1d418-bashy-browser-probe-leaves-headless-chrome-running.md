---
id: 585592f1d418
kind: bug
title: bashy browser probe leaves headless Chrome running for days; it steals the person's Chrome from the Dock
seq: 3846
status: done
priority: p1
labels:
    - browser
    - macos
created: 2026-12-08T17:06:11.321492Z
closed: 2026-12-08T17:59:47.263107Z
---

Product defect reproduced on the macOS dev box at Yoke e81ce4e0 with go test -count=1 -run "^TestProbeStopsOnCallerExit$" ./pkg/browser/probe and a Go fake launcher. The fake still owns the port after its caller exits. Path-history bisect locates the detached auto-launch in 1f86e41c (its parent lacks detached auto-launch); 3de327a1 adds the throwaway profile and keeps initialized cache profiles on that same launch path. The short-lived caller starts Chrome in a new session or detached process group and its Wait goroutine dies with it. Neither profile path has a surviving owner or idle policy. Preserve shared probe sessions with a recorded supervisor, bounded startup handoff, and idle reaping.


Fixed 2026-12-08, yoke 072d2ff6. Root cause: 1f86e41c detached the probe Chrome while keeping Wait in the short-lived caller, so the browser outlived it with no owner (both the temp-dir and cache profiles). Now a supervisor per debugging port owns the browser, startup stays tied to the caller until ready, reuse refreshes a five-minute idle deadline, then the owner stops and reaps it. Tested with a fake browser (caller exit, abrupt exit, idle); Windows and Linux vet clean.
