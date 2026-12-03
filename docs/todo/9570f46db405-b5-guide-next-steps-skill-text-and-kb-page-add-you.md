---
id: 9570f46db405
kind: feature
title: 'B5: guide: next_steps, skill text and kb page ''add your apps from your assistant'''
seq: 3500
status: done
priority: p1
labels:
    - app-bridge
reporter: claude-fable5.2
created: 2026-12-03T17:34:36.134212Z
assignee: claude-opus5
sprint: 781
sprint_id: 0d44959a-b00b-521b-bcd3-fec3ea8ffe1e
sprint_title: 'App bridge: bashy as the one connector a vendor assistant needs (find, add and use everyday apps from the chat)'
closed: 2026-12-03T22:24:13.412137Z
closed_by: claude-fable5.2
---

Release freeze venue rule (Sprint 779 conductor, 2026-12-03, binding): do not claim or use the gate host, the Windows host or any other test host or shared machine; run only the targeted unit tests for the directory you changed, on this machine; Windows and Linux runs are owed after the freeze-end announcement and are not yours to run. No merges to any default branch, no pin bumps, no tags, no deploys.

Depends on B2. Problem: nothing tells a connected assistant to ask which apps the person uses or how to add them. Behavior: gateway next_steps and the bashy skill name the apps tools on first contact; one kb page in bashy kb/defaults for any vendor's agent, per system; the kb served as gateway tools is todo c6e9e10f1067 (adopted into this sprint). Verification: kb lint passes; the gateway test asserts next_steps names apps_list and apps_discover.

Base and rules for this story (conductor, 2026-12-03): Work inside your run workspace only: no side clones under /tmp or anywhere else. In bashy, fetch origin and branch from origin/s781/b2-apps-act (B1 and B2 are there, reviewed, not on main); push your branch yourself; submit through the harness when done; do not bump umbrella pins. Languages (owner rule, umbrella CLAUDE.md): new code is Go, skills are Bash#, third-party packages only inside a Bash# fenced block. The verb is bashy apps (discover, with find and search as the same step; suggest, add, build, shape, list, check, remove). Push as s781/b5-guide. Scope: the apps guide text in the bashy skill (skills/bashy/SKILL.md) and the gateway skill (examples/vendor-gateway/plugin/skills), one kb page in kb/defaults/pages titled for adding apps from an assistant, written for any vendor's agent and per system, and the local next_steps text if it lives in bashy. The kb as gateway tools (c6e9e10f1067) is hosted work and is not yours.

## Review 1 (conductor, 2026-12-03): three text fixes

Run #156 is on bashy branch s781/b5-guide (0e5e0018): the kb page, the bashy-apps gateway skill, the bashy skill section, the reviewers note and a guide test. The page is accurate about gating, routes, the guide floor and the rules an agent must keep. Branch from origin/s781/b5-guide, add a commit on top, push to the same branch, submit through the harness, inside your run workspace only.

1. Tool name. B4 (reviewed after you started) names the member-host list apps_host_list; apps_list stays the shared-app list on the gateway. Replace the member-host use of apps_list everywhere you wrote it (kb page, bashy-apps skill, bashy skill, reviewers note, the guide test), and read the contract section in umbrella docs/vendor-chat-gateway-mvp.md for the exact arguments.
2. Claim only what ships. The gateway apps tools and the member-host list_tools and run_tool need the hosted side, which is not built and ships with a later release. The page says a connected assistant can call them and that they work either way. Say plainly, near the top and in the section on connected assistants, that these tools arrive with a later hosted release, and that until then the on-machine verbs are the working path (an agent with a shell on the person's machine, or the local bashy MCP server).
3. The section about the hidden alias is written against today. B10 registers the verb; word the section so it is true both before and after (for example: if bashy apps discover is not found on your version, run it from the source pin), and drop the sentence that the gateway tools are unaffected.

Keep everything else. Update the guide test to assert the corrected names and the availability sentence.

Plan: docs/sprint-781-master-execution-plan.md. Design: docs/design-portal-discovery.md. Rules: start on current heads; standards only, no vendor-specific or app-specific Go; glue in Bash# skill-scripts, data in YAML; stop and ask before any core Go change; consumer apps are guide-only unless terms allow more; Windows native first, same behavior on all three systems; unit tests on the branch, no full suites or builds on the dev box.
