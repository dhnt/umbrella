---
id: a725e2f48016
kind: feature
title: 'T2: MCP parity: the social verbs as typed MCP tools from their existing cobra schemas, with a guard test'
seq: 3515
status: done
priority: p1
labels:
    - social
    - parity
reporter: claude-fable5.2
created: 2026-12-03T20:49:14.395426Z
assignee: codex-gpt6.2-sol
sprint: 782
sprint_id: 757454c9-e7d2-5d7c-8e41-6b6ad38a03a9
sprint_title: 'Social parity: the user''s agent does every niwota.info operation through the bashy CLI or MCP; niwota.info landing page'
closed: 2026-12-03T22:46:36.450177Z
closed_by: claude-fable5.2
---

THIS RUN: in the bashy submodule of your run workspace, branch s782/t2-mcp-parity from the current bashy default branch (origin/main). First commit: bump every github.com/qiangli/yoke module line in go.mod from its current pseudo-version to v0.0.0-20261203222414-1cdbab5a (yoke main 1cdbab5a, which carries T1: profile, contacts and sphere chat on the paired identity, the write grant, and profile card remove); get the exact pseudo-version with 'GOWORK=off go list -m github.com/qiangli/yoke@1cdbab5a'; update go.sum; 'GOWORK=off go build ./...' must pass. Then the story. Regenerate the embedded mirror if any examples change (cd internal/agentos/adapterembed && GOWORK=off go run ./sync.go) and update help snapshots with BASHY_UPDATE_SKILL_GOLDEN=1 only if your change legitimately alters them. Targeted tests only: go test ./internal/agentos/ -run '<your tests>' (the full package takes over ten minutes and must not be run here). Push the bashy branch yourself; do not bump umbrella pins; no side clones outside the run workspace.


Merges S3 and S6. profile is already a cobra verb with a generated schema (bashy internal/agentos/cobra_schema.go, cobraSchemas, social.NewProfileCmd); contacts and sphere chat should be the same. Behavior: expose the social verbs as typed MCP tools generated from those schemas, in the default tool set or a social tool set, with no second implementation; writes follow the existing effect policy and gating; the three hand-written social tools on the outpost profile move onto the same path or are shown to call the same code. Guard: one cheap test that every social verb and subcommand has a schema-backed MCP tool and fails naming the one that does not. Core change in bashy. Verification: the guard passes and fails when a verb is hidden from the tool set; each tool returns what its verb returns for a read and is gated for a write.

Plan: docs/sprint-782-master-execution-plan.md. Owner triage 2026-12-03: reuse what exists (shaping workflow, circles, cobra schemas); the CLI is the default surface and MCP comes from the same schemas; no new REST surface, new operations are CLI verbs over the existing wire. Rules: start on current heads; new code is Go, skills are Bash#, third-party packages only inside a Bash# fenced block; one implementation behind verb and tool; a token never appears in output, logs, records or a model's context, asserted by a test; work inside the run workspace; targeted unit tests only on this machine; no test host before the Sprint 779 freeze-end announcement; hosted work is filed in the hosted store against the public contract.
