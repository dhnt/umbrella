---
id: 575433b18795
kind: feature
title: 'B4: gateway reach: member-host list_tools and run_tool, plus apps_discover, apps_list, apps_add, apps_build'
seq: 3499
status: done
priority: p1
labels:
    - app-bridge
reporter: claude-fable5.2
created: 2026-12-03T17:34:35.714436Z
assignee: codex-gpt6-sol
sprint: 781
sprint_id: 0d44959a-b00b-521b-bcd3-fec3ea8ffe1e
sprint_title: 'App bridge: bashy as the one connector a vendor assistant needs (find, add and use everyday apps from the chat)'
closed: 2026-12-04T01:10:43.906525Z
closed_by: claude-fable5.2
---

THIS RUN (review 4, local end only): the hub side now exists on a hosted branch and its review found two defects in the local end, from reading the code; verify each first, then fix what is real. In the bashy submodule of your run workspace, branch s781/b4-approve-fix from the current origin/main. (1) Approving through the gateway. The apps script's gated JSON for apps_add and apps_build reports the content digest as 'digest' and the ask id as 'approval', while the gateway approve tool sends approval_id and digest to the machine, where the conductor's approve path (yoke ask.ApplyRemote) compares the digest against the approval's plan token derived from the key apps-<verb>-<digest>. Write a test that takes the real gated answer of apps_add (fake doors), feeds exactly its approval id and digest through the same code path the gateway approve directive uses on the machine, and then repeats the call and sees it done and registered once. If it fails, fix it so the gated answer carries 'approval_id' and a 'digest' that this path accepts (keep 'approval' as an alias if something reads it), with the approval still bound to the digest of what was shown: a changed tool must need a new approval, and that must stay asserted. (2) Flag guard. internal/agentos/mcp_gateway_apps.go puts name and need on the script's command line unchecked: refuse values that start with '-' (and pass them after '--' where the script accepts it), with a test. Core Go change in bashy is authorized for this story. If the fix belongs in yoke, say so in the result and do not edit yoke. Targeted tests only: go test ./internal/agentos/ -run '<your tests>' and the examples/apps module tests; never the whole agentos package. Regenerate the embedded mirror if examples change. Push the bashy branch yourself; no pin bumps; no side clones.


Release freeze venue rule (Sprint 779 conductor, 2026-12-03, binding): do not claim or use the gate host, the Windows host or any other test host or shared machine; run only the targeted unit tests for the directory you changed, on this machine; Windows and Linux runs are owed after the freeze-end announcement and are not yours to run. No merges to any default branch, no pin bumps, no tags, no deploys.

Depends on B2. Problem: what a person registers on their machine is visible only on the local MCP server; a vendor assistant on the gateway sees a fixed tool list. Behavior: the local end (bashy internal/agentos mcp_gateway*.go) serves typed apps_discover, apps_list, apps_add and apps_build, and the member's own list_tools and run_tool under that machine's effect policy and audit; apps_add and apps_build answer gated until the person approves. Add the public wire contract to docs/vendor-chat-gateway-mvp.md. The hosted side is filed in the hosted store against that contract only. Related, not duplicated: 0fbc6e9efdf8, fba8f4796ded. Verification: GOWORK=off go test ./internal/agentos -run TestGateway; a registered command added after connect is callable through run_tool without reconnecting.

Base and rules for this story (conductor, 2026-12-03): Work inside your run workspace only: no side clones under /tmp or anywhere else. In bashy, fetch origin and branch from origin/s781/b2-apps-act (B1 and B2 are there, reviewed, not on main); push your branch yourself; submit through the harness when done; do not bump umbrella pins. Languages (owner rule, umbrella CLAUDE.md): new code is Go, skills are Bash#, third-party packages only inside a Bash# fenced block. The verb is bashy apps (discover, with find and search as the same step; suggest, add, build, shape, list, check, remove). Push as s781/b4-gateway-reach. Scope here is the local end only, in bashy internal/agentos mcp_gateway*.go: typed apps_discover, apps_list, apps_add and apps_build that call the apps skill-script and return its JSON (apps_add and apps_build answer gated until approved), and the member's own list_tools and run_tool served on the outpost profile under the machine's effect policy and audit. Write the public wire contract for these as a new section of umbrella docs/vendor-chat-gateway-mvp.md in your branch of the umbrella workspace (docs only). Do not touch the hosted service. Close B2's residual 1 while you are in examples/apps: add a test asserting the audit record for add, build and remove.

## Review 2 (conductor, 2026-12-03): one gap, continue

Run #155 is on bashy branch s781/b4-gateway-reach (8d1914bc): typed apps_discover, apps_host_list, apps_add and apps_build that return the script's JSON unchanged; list_tools and run_tool reaching a command registered after connect; the audit test for add, build and remove. I ran the gateway and apps tests: pass. The name apps_host_list is accepted. Branch from origin/s781/b4-gateway-reach, add a commit on top, push to the same branch, submit through the harness, inside your run workspace only.

The gap: mcpGatewayAppsGate answers gated for every add or build that is not a dry run, with no condition, and no test shows an approved add or build ever executing through the gateway. Either show, with a test using fakes, the full path: the call is gated, the person approves on the pull route, the approved call runs the script and returns connected, and a second sync call is not executed twice; or, if no such path exists for these tools, remove the unconditional gateway gate and let the apps skill-script's own digest-bound approval answer (its JSON status gated, then connected after bashy approve), mapping that status to the gated reply shape. State in the submit note which you did and why. Do not weaken the existing assertions.

## Review 1 (conductor, 2026-12-03): incomplete, continue

Run #153 delivered only the wire contract, now in umbrella docs/vendor-chat-gateway-mvp.md as a draft. No code was written. The standing rule below says to stop before any core Go change; for this story that rule does not apply: the change to bashy internal/agentos mcp_gateway*.go, and its tests, is authorized and is the story.

Do now, in bashy on a branch from origin/s781/b2-apps-act, inside your run workspace, pushed as s781/b4-gateway-reach and submitted through the harness:

1. Typed tools on the outpost profile that run the apps skill-script and return its JSON unchanged: discover, the member-host list, add and build. add and build answer gated until the person approves; a dry run registers nothing.
2. The member's own list_tools and run_tool on the outpost profile, under the machine's effect policy and audit, so a command registered after connect is callable without reconnecting.
3. Naming: no tool name may have two reply schemas. apps_list already means the shared-app list on the gateway, so give the member-host list its own name, update the contract section to match, and say which name you chose and why an agent would guess it.
4. Tests with fakes only: each typed tool returns the script's JSON; add and build are gated before approval; run_tool reaches a command registered after the server started; a refused call claims no execution key. Also add to examples/apps a test asserting the audit record for add, build and remove (B2 residual).
5. No hosted service change.

Plan: docs/sprint-781-master-execution-plan.md. Design: docs/design-portal-discovery.md. Rules: start on current heads; standards only, no vendor-specific or app-specific Go; glue in Bash# skill-scripts, data in YAML; stop and ask before any core Go change; consumer apps are guide-only unless terms allow more; Windows native first, same behavior on all three systems; unit tests on the branch, no full suites or builds on the dev box.
