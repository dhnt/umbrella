---
id: 90447721114f
kind: feature
title: 'Gateway gate S4: dry run first for approve-group gateway calls; the approval binds to the plan digest'
seq: 3906
status: done
priority: p0
labels:
    - security
    - gateway
    - mcp
created: 2026-12-09T19:31:22.19964Z
assignee: claude-opus5.5-s822
sprint: 822
sprint_id: c9b5c298-aab3-5908-9b31-96f5dabe548f
sprint_title: Vendor assistants reach outpost tools (TaaS) and today push
closed: 2026-12-10T03:04:32.070832Z
closed_by: claude-opus5.5-s822
---

S4 of 87d3f426: dry run first, and the approval binds to the plan.

For gateway calls in the approve group (S1), before raising the approval: produce a plan by running the command's preview (--dry-run or --explain, bashy common options) under the same cap; the plan lists the commands, effects and files it would touch. The approval request carries the plan text and its digest; on approve, the call runs only if a fresh preview still matches the digest, else it is refused with "the plan changed; ask again". A command with no preview says "no preview; runs contained in WORKDIR" (S3) or "no preview" and still needs approval. allow, audit and never groups take no dry run.
The approval path today: a gated sync call settles on the pull route, where the gateway conductor (yoke/pkg/weave/gateway_directive.go awaitApproval, approval bound to a digest) raises it. Reuse that digest binding; keep the change in bashy unless the plan must travel in the directive (then yoke, minimal, say so first).
Acceptance: cp A B from a gateway call returns a plan and waits; approving runs it once; changing A between plan and approve makes the run refuse; a sprint board call takes no dry run; tests in the gateway test style.
Parent story 87d3f426 (owner decisions 2026-12-09). Depends on S1 4249de2d (gateway subshell, group table, no PATH). Constraints: bashy only; never change the sh, coreutils or bashsharp pins; local terminal and local MCP stdio unchanged; refusals name the cause and the fix; targeted go tests only; no containers or podman on this machine; do not merge or push to main.
