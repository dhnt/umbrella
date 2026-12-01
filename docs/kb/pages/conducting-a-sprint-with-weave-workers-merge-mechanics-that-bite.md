---
id: 01a20fea-ee67-7ef8-8d1f-91cea6a8ef7d
seq: 23
form: page
type: lesson
title: 'Conducting a sprint with weave workers: merge mechanics that bite'
description: 'WHEN conducting a bashy sprint with weave workers across umbrella submodules: fetch the shared submodules (git -C yoke|bashy|outpost fetch origin) before ''sprint assign'', or workspace hydration fails with ''not our ref''; prefer a fresh run over ''weave start --resume'', which can spin at 100% CPU without spawning (703 bug 5771d343); workers often stop before submitting, so review the diff, rebase, run a targeted test, push, then ''weave abandon N --disposition superseded --reason integrated:<sha> --yes'' and ''sprint submit'' + ''accept''; review every worker diff, because 706 R10 shipped a served site that followed ANY principal''s activation; pass BASHY_SPRINT_LEASE_TOKEN to every verb, since a dry run without it is logged as a scorecard bypass; bump umbrella pins from a separate worktree with git update-index --cacheinfo and pathspec commits.'
status: validated
evidence: 'Sprint 762 (2026-12-01): (1) a story body containing ''Sprint: #N'' links the story to sprint N when its frontmatter has none, so sprint end refuses (''still todo''); write commit-trailer templates as ''Sprint: #<the sprint that takes this up>''. (2) run weave pull with BASHY_AGENT set to the run''s agent, or the merge commit is unattributed and the scorecard auto-fails detected-bypass (todo b18d042d). (3) weave pull fails ''not our ref'' after a worker rebased and re-pinned; merge by hand in a clean worktree with -c submodule.recurse=false and gitlinks via update-index --cacheinfo (todo c6992f31). (4) every assign needs --verify; put the no-builds-on-the-dev-box venue rule in every brief.'
source:
    tool: claude
created: "2026-11-24T23:36:24Z"
updated: "2026-12-01T03:55:38Z"
---
