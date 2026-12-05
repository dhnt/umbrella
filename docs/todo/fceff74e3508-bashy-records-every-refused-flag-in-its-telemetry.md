---
id: fceff74e3508
kind: feature
title: bashy records every refused flag in its telemetry, so agents' flag wishes are collected without anyone filing them
seq: 3706
status: todo
priority: p2
labels:
    - otel
    - applets
    - agents
created: 2026-12-05T17:52:48.24936Z
---

Owner, 2026-12-05, agreed: do not rely on agents noticing and filing. bashy itself records each refused flag, using bashy otel.

Why: workspace rule 'Agents are the customer' (umbrella CLAUDE.md). A flag that is legitimate for the real tool and refused by a bashy pure-Go applet is a p0 defect; a flag no tool has, but that is reasonable, is a wish. Both are seen today only when an agent remembers to file. Case: the Sprint 794 lane went red on bashy jq --argjson; the same gap had been hit many times before with no record.

Asked, smallest robust change:
- Where an applet or bashy verb refuses an unknown flag (one shared place in the flag parsing, not per applet), record a telemetry event: the command, the flag name as written, the exit code, the bashy version, the calling agent family when known. Never the flag's value, the arguments, the working directory or any file content: a value can be a secret.
- A query verb beside the existing ones (bashy otel failed, guessed, why-slow): refused flags grouped by command and flag, with counts and first and last seen, bounded and agent-readable, with --json.
- From there the triage is an agent's: a real-tool flag becomes a p0 todo, a recurring wish becomes a todo. Decide at source whether the report can mark which flags the real tool documents.
- Recording never changes the refusal itself: same exit code, same error with cause and fix.
- Local only, like the rest of bashy otel; nothing leaves the host.

Check at source first: how exec spans are recorded today (bashy otel failed already groups failed exec spans by command), whether the refusal can ride on that span as an attribute, and what happens when the telemetry stack is not running (must cost nothing and fail silent for the recording only). Related: todo 1c027053 (jq flags).

## Owner, 2026-12-05 (second): this is part of a bigger topic

Recorded refusals are a feed for automatic shaping of a bashy installation, the same shaping workflow as the field loop (runtime errors and issue feeds), not a feature of its own. A wish may be right for one installation and not apply generally, so each one has two possible outcomes, decided separately:

- shaped locally for that installation (`bashy shape`, `bashy commands add`), by that installation's own agents under its owner's rules;
- proposed for the product, only when it holds generally. A flag the real tool documents always belongs here.

Nothing collected on one installation changes another, and nothing leaves the host unless its owner sends it. Do not build this todo alone: plan it with the automatic feed and shaping design. The recording part stays small and may come first if that plan wants it.
