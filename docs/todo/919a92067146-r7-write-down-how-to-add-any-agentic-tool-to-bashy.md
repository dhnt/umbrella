---
id: 919a92067146
kind: doc
title: 'R7: Write down how to add any agentic tool to bashy'
seq: 3550
status: done
priority: p2
labels:
    - takeover
reporter: claude-fable5.2
created: 2026-12-04T08:33:14.792465Z
assignee: claude-opus5.5-s499
sprint: 785
sprint_id: c28c2650-f1ea-5c18-8b60-c1b6d8d2d70e
sprint_title: 'Agent-tool bridge method: any vendor surface, Claude as second default'
closed: 2026-12-04T10:20:36.59825Z
closed_by: claude-fable5.2
---

Plan: docs/sprint-785-master-execution-plan.md. Repository: bashy (kb/defaults). Write ONE kb page, 'add an agentic tool to bashy', that lets an agent take a tool the plan does not name from nothing to a verified connection by following the page alone. OpenAI and Anthropic are the worked defaults, never the list. Next users of the page: the Google (agy, Gemini) and Meta (Muse) pilots.

Read first: internal/agentos/connect_recipes.yaml (the header comments, and the surfaces and not_targeted rows added by R1), bashy connect --gateway --list, bashy install-agent --help (the --all mode from R3), kb pages connect-vendor-agent-uis, pair-first-then-connect-your-assistant and install-a-vendor-assistant-s-desktop-app-dots-duet-spark-muse-an, and examples/vendor-recheck.

The page covers, as steps with the exact commands: 1 decide which of the vendor's tools are in scope (native tools only; latest and unlikely to be retired; record the rest as not_targeted with a reason); 2 add the catalog row and one surface profile per native surface, every fact with a source and date, 'unverified' where no source says; 3 run the schema test; 4 the two doors (remote connector for web, desktop and mobile; local server for the terminal agent) and bashy install-agent AGENT --all where a writer exists, or how to add a writer row where none does; 5 pair first; 6 the verification ladder L0 to L4 and the read-only hosts check; 7 the pilot checklist per surface (connect, call a tool, approval by declared capability with the fallback, one third-party app through bashy alone) and where to record dated results; 8 vendor-recheck for the monthly re-check. Link, do not copy, the pages above.

Constraints: no vendor-specific procedure beyond the two worked examples; hosts by role; kb lint and the kb defaults tests pass; add it to kb/defaults/index.md and start-here. Acceptance: kb checks pass; the conductor can follow the page cold for a tool not named in it without asking a question.
