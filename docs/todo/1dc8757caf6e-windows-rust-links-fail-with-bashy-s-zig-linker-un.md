---
id: 1dc8757caf6e
kind: bug
title: 'Windows: Rust links fail with bashy''s zig linker, ''unable to find dynamic system library synchronization'' (tour islands/rust red)'
seq: 4145
status: assigned
priority: p1
labels:
    - bashy
    - tour
    - windows
    - release
created: 2026-12-12T04:38:00.174039Z
assignee: claude-fable5.2
sprint: 838
sprint_id: 6b83289e-71d4-55cc-bc5d-b6ac241ab697
sprint_title: 'rc.52: validate the dhnt/bashy rename and the shaping route in a release; Go 1.27.5, patched modules, no waived advisories'
---

Tour run 48930552695 against rc.51: islands/rust fails on windows host and stripped: cargo builds through bashy's zig-based linker (zig-link.cmd, zig 0.16.0) and the link of a build script fails with 'error: unable to find dynamic system library synchronization using strategy no_fallback. searched paths: none' (Rust std on Windows links synchronization.lib for WaitOnAddress/WakeByAddress). Source: bashy internal/agentos/ziglink.go (and the zig-link wrapper). Root-cause at source first (which library list zig's mingw target provides; whether the wrapper should map -lsynchronization to the API set or kernel32, or pass zig the right lib), then fix in the wrapper. Acceptance: the tour's 04-islands/rust.bsh passes on the Windows legs (verified by the conductor with the tour workflow against the rc.52 -dev release); a unit test of the argv mapping.
