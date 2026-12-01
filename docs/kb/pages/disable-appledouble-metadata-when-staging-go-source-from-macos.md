---
id: 01a232e1-7360-71c9-bf96-9b5ecd58a879
seq: 35
form: page
type: lesson
title: Disable AppleDouble metadata when staging Go source from macOS
description: 'WHEN streaming a Go checkout from macOS into a Linux gate with tar: set COPYFILE_DISABLE=1 and verify no ._* files arrived. AppleDouble sidecars can contain NUL bytes, match Go source scans, and create a false parser failure even though the repository is clean; remove only confirmed transfer artifacts and rerun the exact gate.'
status: candidate
source:
    tool: codex-gpt5.6-sol-d
    episode: ep-e0eb7e3a679e5ffb
    parent_episode: ep-90865e79986cbf8f
created: "2026-12-01T18:32:45Z"
---
