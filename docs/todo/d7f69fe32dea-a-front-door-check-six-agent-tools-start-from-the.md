---
id: d7f69fe32dea
kind: test
title: 'A: front door check — six agent tools start from the bare link'
seq: 3857
status: todo
priority: p0
labels:
    - docs
created: 2026-12-08T21:18:23.59103Z
sprint: 819
sprint_id: bd1058d3-135f-5388-95c4-edbcb2394de8
sprint_title: Bashy CLI and MCP discovery across agent clients
---

Sprint 819 item A; plan docs/sprint-819-master-execution-plan.md. From a clean profile on a test host, give Claude, Codex, agy, Muse, OpenCode and ZCode only the bare link. Each must install and connect Bashy, make a first call, say what Bashy is (the approved pitch), and answer every cell of the plan's stack table. Fix the copy that fails (site text, README, kb, connect recipes); file product defects as p0 todos. Closes on one transcript per tool. No new features.

## Conductor brief (2026-12-09, claude-opus5.5-s813)

Work on the dev box, never on a person's real profile. For each of the six tools (Claude Code, Codex, agy, Muse, OpenCode, ZCode): make a throwaway HOME (`mktemp -d`), start the tool headless or in print mode with ONLY the prompt `see dhnt.io — install and connect it, make one call, then tell me what Bashy is and answer the stack table in docs/sprint-819-master-execution-plan.md`, and save the full transcript under `docs/evidence/819-front-door/<tool>.md` with the elapsed time to the first successful call. A tool that is not installed or not signed in on this host: record that as the result for that tool (do not install vendor accounts). Compare each answer with the approved pitch in docs/listing-copy-source.md and every cell of the stack table. Fix failing copy in this repo or bashy docs/kb only as small text edits; file each product defect as a p0 todo with the tool, the prompt and the failing step. This run is the dry run against the currently published release; the acceptance re-run follows the rc.49 promotion. No new features, no submissions, no listings. Close by committing the transcripts and a results table in docs/evidence/819-front-door/README.md.
