---
id: c37e3e8b040f
kind: feature
title: 'T4: acceptance: one sandbox run covering T1 to T3, by CLI and by MCP'
seq: 3511
status: done
priority: p1
labels:
    - hosted
created: 2026-12-03T20:40:19.296549Z
assignee: claude-fable5.2
sprint: 782
sprint_id: 757454c9-e7d2-5d7c-8e41-6b6ad38a03a9
sprint_title: 'Social parity: the user''s agent does every niwota.info operation through the bashy CLI or MCP; niwota.info landing page'
closed: 2026-12-04T08:32:56.56308Z
closed_by: claude-fable5.2
---

Was S7. Owner rule 2026-12-03: bashy is for agents; every niwota.info and social operation is doable by the person's agent through the bashy CLI or MCP, with no manual web step. The failed live test behind it: the owner's agent could read the profile but could not make it public (insufficient_scope, profile:write). Behavior: one sandbox end-to-end run, with fakes, twice: by CLI and by MCP: the agent asks for write access, the owner approves, the agent sets visibility and a card, follows and syncs a contact, reaches them, sends a chat message, then shapes the public page and one circle's page and undoes one. Runs once on the gate host in minutes. The live check, the owner's agent publishing the owner's card on niwota.info, is an item on the next hosted release train, not sprint acceptance. Verification: both routes pass with fixture names recorded.

Plan: docs/sprint-782-master-execution-plan.md. Owner triage 2026-12-03: reuse what exists (shaping workflow, circles, cobra schemas); the CLI is the default surface and MCP comes from the same schemas; no new REST surface, new operations are CLI verbs over the existing wire. Rules: start on current heads; new code is Go, skills are Bash#, third-party packages only inside a Bash# fenced block; one implementation behind verb and tool; a token never appears in output, logs, records or a model's context, asserted by a test; work inside the run workspace; targeted unit tests only on this machine; no test host before the Sprint 779 freeze-end announcement; hosted work is filed in the hosted store against the public contract.
