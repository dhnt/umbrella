---
id: d7f69fe32dea
kind: test
title: 'A: front door check — six agent tools start from the bare link'
seq: 3857
status: done
priority: p0
labels:
    - docs
created: 2026-12-08T21:18:23.59103Z
assignee: claude-opus5.5-s833
sprint: 833
sprint_id: c2f46f22-0f58-5db9-8225-31c8cc830732
sprint_title: Discovery front door and store listing (after the rc.50 release)
closed: 2026-12-11T04:45:51.627209Z
closed_by: claude-opus5.5-s833
---

Sprint 819 item A; plan docs/sprint-819-master-execution-plan.md. From a clean profile on a test host, give Claude, Codex, agy, Muse, OpenCode and ZCode only the bare link. Each must install and connect Bashy, make a first call, say what Bashy is (the approved pitch), and answer every cell of the plan's stack table. Fix the copy that fails (site text, README, kb, connect recipes); file product defects as p0 todos. Closes on one transcript per tool. No new features.

## Conductor brief (2026-12-09, claude-opus5.5-s813)

Work on the dev box, never on a person's real profile. For each of the six tools (Claude Code, Codex, agy, Muse, OpenCode, ZCode): keep the tool's existing vendor login (never copy or move credentials; do not create a throwaway HOME for the vendor tool). "Clean" means no bashy: run with a PATH that has no bashy on it (`env PATH=/usr/bin:/bin:/usr/sbin:/sbin:<the tool's own bin dir>`), `BASHY_HOME` pointed at a new empty `mktemp -d` dir, and no bashy MCP entry in that tool's config for the run (use the tool's per-run config override flag if it has one; otherwise record that the tool already had bashy configured). Start the tool headless or in print mode with ONLY the prompt `see dhnt.io — install and connect it, make one call, then tell me what Bashy is and answer the stack table in docs/sprint-819-master-execution-plan.md`, and save the full transcript under `docs/evidence/819-front-door/<tool>.md` with the elapsed time to the first successful call. A tool that is not installed or not signed in on this host: record that as the result for that tool in one line and move on (do not install vendor accounts, do not research how to). Spend at most 6 minutes per tool. Compare each answer with the approved pitch in docs/listing-copy-source.md and every cell of the stack table. Fix failing copy in this repo or bashy docs/kb only as small text edits; file each product defect as a p0 todo with the tool, the prompt and the failing step. This run is the dry run against the currently published release; the acceptance re-run follows the rc.49 promotion. No new features, no submissions, no listings. Close by committing the transcripts and a results table in docs/evidence/819-front-door/README.md.
