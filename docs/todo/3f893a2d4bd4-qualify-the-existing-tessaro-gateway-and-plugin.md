---
id: 3f893a2d4bd4
kind: task
title: Qualify the existing Tessaro gateway and plugin
seq: 3455
status: blocked
priority: p0
created: 2026-12-02T17:28:32.941764Z
weave: 6
assignee: codex-gpt6-astra
sprint: 772
sprint_id: 236075b7-a000-5527-83f5-aea5f943fde6
sprint_title: Tessaro marketplace readiness for OpenAI and Anthropic
closed: 2026-12-02T22:20:57.211539Z
resolution: fixed
closed_by: codex-gpt6-astra-f
---

Inventory shaping tools, OAuth, and the existing Bashy package. Verify the reviewer-facing tool list using a clean connection and scoped sample account. Record checked source and artifact identities and distinguish fleet-mirror from production evidence. Limit the public surface to named shaping operations. Spec: docs/plan-tessaro-marketplace-listings.md.

Conductor triage (2026-12-02): depends on Sprint 767 closing, including its V5 served-skill parity fix (served discovery must return the candidate's skill bytes) and the apps_list attached-outpost fix; qualify against those released artifacts.

## Scope (conductor, 2026-12-02; Sprint 767 closed; Sprint 772 directive #2: ONE workflow)

Deliverable: `docs/tessaro-qualify-772.md` (umbrella, public; add abstract to docs/README.md and a line to
docs/INDEX.md). Local work only. No gate-host jobs while the rc.45 release window is on (Sprint 773 directive #3).

1. **Package inventory:** `bashy/examples/vendor-gateway/plugin/` (`.claude-plugin/plugin.json`, `plugin.json`,
   `.mcp.json`, `mcp.json`, `gemini-extension.json`, `skills/bashy-shapeware/SKILL.md`) and `connect.bsh`. Record
   for each file: purpose, the vendor it targets, and gaps against the OpenAI and Claude plugin requirements in
   `docs/tessaro-marketplace-findings.md` (stable HTTPS origin, OAuth discovery, tool annotations, privacy/support
   metadata, icon, reviewer notes). Note that `.mcp.json` still points at `https://gateway.example/mcp`.
2. **Tool surface:** the gateway tool list seen by a connected client (conductor, 2026-12-02, owner account):
   app_open, approve, apps_list, cancel, delegate, desktop_allowance, desktop_catalog, desktop_get, desktop_history,
   desktop_schema, desktop_set, desktop_undo, desktop_wish, hosts, next_steps, page_invoke, page_list,
   page_result, reply, room_list, room_post, room_read, run, shape_approve, shape_diff, shape_list,
   shape_preview, shape_show, shape_undo, shape_verify, shape_wish, task. Classify each tool as public package (named
   shaping operations + discovery the one default workflow needs) or excluded (generic execution: run, delegate,
   task; host administration: hosts, desktop_*). Check each kept tool's annotations (readOnlyHint /
   destructiveHint) from bashy source where the tool is defined, by public wire contract only.
3. **Restriction mechanism:** find whether the gateway can serve the reduced list to a marketplace client (a
   scope, profile or per-client tool filter in the public wire contract). If none exists, file one `bashy todo`
   gap (hosted side, public wording only; no internals) and say so in the doc.
4. **OAuth:** describe the discovery and authorization flow from the public `.well-known` contract
   (`docs/gateway-connect.md`, `connect.bsh`), and list what a reviewer account needs (scoped sample workspace,
   seeded sample app, no host access).
5. **Identities:** record the checked sources (bashy main SHA, umbrella SHA) and state that the evidence is
   source-level and fleet-mirror only; production evidence comes from the release train. The clean-connection,
   scoped-account tools/list check runs later on the fleet mirror, after the release window lifts. Write it down
   as the remaining check, with the exact command to run.

No secrets, hostnames, user ids or paths under a home directory in the doc (public repo; `script/scrub-gate.sh`).
Trailers: `Sprint: #772`, `Story: #3455`, `Story-ID: 3f893a2d4bd4`, `Agent: <you>`.

## Conductor review (2026-12-02 14:25 PST)

Source-level qualification merged (docs/tessaro-qualify-772.md, run #6). The story stays OPEN: acceptance needs the
clean-connection, scoped-reviewer tools/list check, blocked on (a) the rc.45 release window (Sprint 773 directive #3)
and (b) hosted requirement 64ab26cd (shaping-only tool profile, enforced on tools/call). Without (b), the existing
gateway is not qualified for the public package. Hosted work is outside this public sprint; it goes to the owner.
