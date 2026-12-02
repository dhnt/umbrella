---
id: 6aaafb376f45
kind: bug
title: 'sh/engine: on Windows a while-read loop fed by a pipe over 4 KiB whose body starts a process hangs'
seq: 3466
status: todo
priority: p1
labels:
    - windows
    - engine
reporter: claude-opus5.5
created: 2026-12-02T20:58:09.748398Z
---

On Windows the shell engine (sh fork, used by bashy) hangs when a while-read loop is fed by a pipe whose producer writes more than the 4 KiB Windows pipe buffer and the loop body starts a process.

Root cause (Sprint 770 R, rc.44 QA, recorded on the sprint thread 2026-12-02): bashy-defaults.bsh piped DEFAULT_COMMANDS (4,252 B since rc.43; it crossed 4 KiB at bashy 68fa8c05) into `while read ...; do out=$("$BASHY" commands show ...); done`. On Windows, apply and status hung with no child process and idle CPU. The installer's 3-minute defaults step then killed it ("defaults: not applied (exit status 1)"). macOS and Linux pipe buffers (16-64 KiB) hide the defect.

Size repro (Windows native, gate host, published rc.44-dev bashy.exe):
  data=<N lines of ~147 B>
  printf '%s\n' "$data" | while IFS='|' read -r name rest; do out=$("$BASHY" commands show "$name" --json 2>/dev/null) || true; echo "did $name"; done
N=2 (293 B) and N=20 (2,939 B) complete. N=40 (5,879 B) and N=80 (11,759 B) hang (>60 s, no child spawned).
- Plain shell: `bashy --norc script.sh` hangs the same as --bashsharp, so it is not Bash#-specific.
- An older installed bashy engine hangs too, so the defect is latent and pre-existing.
- A spawn-free body (`out=$(echo "$name")`) completes.
- Feeding the loop with a here-string (`done <<< "$data"`) or a newline-split for loop completes N=80 in 7 s.

Product workaround shipped: bashy C4 22600fe6 (here-string loops + TestApplyLargeListDoesNotHang / TestNoPipeFedLoops).

Fix in the engine, where the cause lives: find why a pipeline producer blocked on a full Windows pipe stalls process start in the consumer (no CreateProcess observed). Add a Windows test in sh with a >4 KiB producer and an external spawn in the consumer loop. Any user script with this shape hangs on Windows today.
