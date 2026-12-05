---
id: 01a243b9-3a9d-7330-ada4-d5a639cbf92d
seq: 38
form: page
type: gotcha
title: Gate-lane archive copies break git-tracked-tree tests
description: 'WHEN running Go suites on the Linux gate lane from git archive copies: an archive has no .git, and if it sits inside another checkout, tests that hash tracked trees via git ls-files see an empty file list and fail with the empty-tree hash while passing in a real checkout. Give such tests a real checkout or file the failure as a venue artifact with that cause. Also: lane jobs die when the last ssh session closes, so run each suite as one foreground call and keep logs on the lane.'
status: candidate
source:
    tool: muse-wonder-e
    episode: ep-8c079362c3e21860
    parent_episode: ep-5accb9c802235e92
created: "2026-12-05T01:02:22Z"
---
