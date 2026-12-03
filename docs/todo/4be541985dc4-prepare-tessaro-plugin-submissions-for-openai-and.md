---
id: 4be541985dc4
kind: task
title: Prepare Tessaro plugin submissions for OpenAI and Claude
seq: 3457
status: done
priority: p1
created: 2026-12-02T17:28:33.445173Z
assignee: codex-gpt6-astra
sprint: 772
sprint_id: 236075b7-a000-5527-83f5-aea5f943fde6
sprint_title: Tessaro marketplace readiness for OpenAI and Anthropic
closed: 2026-12-03T01:10:51.168481Z
closed_by: claude-opus5.5-s773
---

Prepare both reviewer packages using the shared Bashy skill and Cloudbox MCP gateway. Verify endpoint, domain, OAuth, annotations, privacy and support metadata, and sample reviewer access. Run five positive and three negative scenarios from the spec. Prepare the OpenAI walkthrough and at least three Claude examples. Keep credentials private. Spec: docs/plan-tessaro-marketplace-listings.md.

Conductor triage (2026-12-02): packages are prepared and evidenced inside the sprint; the actual external submission is an owner go/no-go outside sprint closure.

## Scope (conductor, 2026-12-02; directive #2: ONE workflow, one plugin for both vendors)

Package preparation only; no submission, no live account actions. Base: bashy origin/main (= umbrella pin).
Inputs: docs/tessaro-qualify-772.md (11-tool boundary, package gaps), docs/plan-tessaro-marketplace-listings.md,
docs/usecase-solo-creator-release.md, bashy examples/workflow/demo (the real-model openai evidence).

1. **One plugin, both vendors** (bashy `examples/vendor-gateway/plugin/`): replace the `https://gateway.example/mcp`
   placeholders with the public gateway origin used in the kb runbook connect-vendor-agent-uis (the public front
   door, not a private host). Add privacy-policy and support URLs, an icon (generic, no vendor marks), and keywords
   for the one shapeable workflow. Keep `.claude-plugin/plugin.json` and the portable `plugin.json` consistent.
2. **Skill rewrite** (`skills/bashy-shapeware/SKILL.md`): the one default workflow, solo first (wish → check →
   preview → owner approval → undo; grow by inviting members into links). Name ONLY the 11 kept tools from the
   qualify doc. Remove every reference to `run`, `hosts`, `task`, `delegate`, desktop_* and room tools.
3. **Reviewer dossier** `examples/vendor-gateway/plugin/REVIEWERS.md`: the 5 positive cases (request,
   verification, preview, approval, rollback) and 3 negative cases (cross-workspace access, non-owner approval,
   stale approval) as exact steps with expected results; the OpenAI walkthrough script; 3 Claude example prompts.
   State plainly that the tool-filter prerequisite (umbrella todo 64ab26cd) is open, and that reviewer credentials are
   provided out of band, never in the package.
4. **Tests:** extend `examples/vendor-gateway/connect_test.go` (or add one) so the package is checked: no
   placeholder origin; manifests agree on name and version; the skill names only kept tools; no credential-shaped
   strings.

Public repo: no secrets, hostnames other than the public product origin, user ids or home paths. Trailers in one
block: `Sprint: #772`, `Story: #3457`, `Story-ID: 4be541985dc4`, `Agent: <you>`.

## Conductor review (2026-12-02 16:15 PST)

Package prepared and landed (bashy be7fd116): one plugin for both vendors with origin https://ai.dhnt.io/mcp,
privacy/support URLs (both return 200; the owner must verify their content), a generic icon, a skill rewritten
around the one default workflow that names only the 11 kept tools, REVIEWERS.md (5 positive and 3 negative cases,
the OpenAI walkthrough, 3 Claude examples), and package_test.go (examples/vendor-gateway ok). BLOCKED for reviewer
evidence: the cases need the hosted shaping-only tool profile (umbrella todo 64ab26cd) and a scoped reviewer account.
Submitting is the owner's go.
