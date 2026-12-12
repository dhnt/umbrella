---
id: 7c26dee76c32
kind: test
title: 'S227 contained preflight: one pass lists every command and flag the self-build path uses and checks each against bashy''s atlas and flag support, plus a keep-going smoke of every step in the target image'
seq: 4193
status: todo
priority: p1
labels:
    - bashy
    - build
    - preflight
created: 2026-12-12T16:14:22.76508Z
sprint: 227
sprint_id: cc25b800-fc53-5591-affd-5068d8bb3c26
sprint_title: 'Bashy is all you need — a simple offline bashy image: download bashy, bashy image build, bashy podman run your Bash# script with --network=none, on every OS'
---

Owner 2026-12-12 asked why the contained build took ~15 attempts. Cause: gaps found serially, one per fail-fast end-to-end run. A static pass (parse the build scripts and dag.md bodies for command names and flags; check each with bashy commands / the applet's flag set) would have flagged install -o/-g, tar -J, git checkout -B, git submodule up front; a keep-going smoke in the image (each step run, all failures collected) the rest. Runs before any roll or dist; its report is the to-do list.

Owner 2026-12-12: "add preflight checks for verifying required preconditions before embarking on a full run" and "more localized/unit tests for checking the scripts/changes before a full run". The preflight therefore also verifies, in one pass, before any roll/dist/gate run:
- the locked image is present and its digest matches image.lock;
- every preloaded input (Go, Python, Zig tarballs; module cache) matches its pin and covers the modules each step needs (incl. adapters and tools/*);
- sources are clean and at the pinned commits (attached to a branch where a tool needs it);
- PATH holds only bashy; the engine is bashy's pinned podman; network mode as intended; disk space;
- a keep-going smoke of each command and flag the steps use, inside the target image;
- unit tests of the driver scripts (fake engine, like bashy-build's tests); the driver is a tested repo tool, not an ad-hoc remote script.
It reports every failure at once; a full run starts only when it is clean.
