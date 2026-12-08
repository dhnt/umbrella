---
id: 41970930b095
kind: feature
title: 'Phase 1 · Route and triage through the chain of command: a ''triage'' request kind any role may decide; p0 runtime errors shape at once under the shape auto guard and only notify; others go to the first seat deciding triage (admin:autofix), whose agent acts by a YAML policy (delegate to shaping or a sprint story, park, escalate) and the reporter hears back'
seq: 3804
status: done
priority: p1
created: 2026-12-08T06:22:12.83945Z
assignee: claude-opus5.5
sprint: 812
sprint_id: a19a788d-766f-5484-a02a-6c3d363a4f5a
sprint_title: 'Auto defect fixing and shaping from real use: dhnt''s own client and hub feed the field loop'
closed: 2026-12-08T13:23:38.940387Z
closed_by: claude-opus5.5
---

Plan: docs/sprint-812-master-execution-plan.md, Phase 1, Route and Resolve. yoke pkg/team + approve: a request kind 'triage' (ref todo:ID) that a custom role may list in decides; routing and timed climb unchanged. A YAML policy (owner-editable, shipped default) with rules on kind, tier, count and source: runtime → p0 shape now; owner feature → accept; visitor feature → park unless owner-tier echo; count ≥ N → raise; anything else → escalate. A Bash# skill-script (team-triage.bsh) is what the admin agent runs: read pending triage requests, apply the policy, act through existing verbs (shape wish --todo, todo edit --sprint/--priority, approve allow/deny with a note, escalate), record the decision on the todo. On close, the reporter is told through its channel (member and owner inbox; visitor: the site request's reply record). Tests with a fake admin agent.

## Review of bashy run #68, 2026-12-07 (manager): sent back

The skill-script works, but it re-implemented the owner rules: a hand-written YAML parser and matcher in a bare `python3` heredoc. That second copy differs from yoke's (it ignores numeric limits) and breaks two rules: a dependency on another language belongs only in a Bash# fenced block, and a missing verb means stop and report, not work around.

Root cause: yoke had no verb exposing the rules. Fix: yoke run #56 adds `bashy approve rules path|show|check|init`, which runs the same evaluate() used at approval. The script is then reworked to call those verbs and `bashy jq`, with no Python. Not merged until then.
