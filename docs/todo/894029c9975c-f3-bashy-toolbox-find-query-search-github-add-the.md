---
id: 894029c9975c
kind: feature
title: 'F3: bashy toolbox find QUERY — search GitHub, add the chosen repo as tool, skill or MCP server on approval'
seq: 897
status: todo
priority: p1
labels:
    - mcp
reporter: claude-fable5.2
created: 2026-11-29T11:36:30.307598Z
sprint: 756
sprint_id: 7890e2f6-a70b-5111-9008-9ca57a43d8eb
sprint_title: 'bashy front door: any popular MCP server, skill or tool through one toolbox'
---

Owner ruling 2026-11-29: no top-50 list or alias file is kept. A person asks for a name (say, notion), toolbox find searches GitHub, the person picks one, toolbox add registers it; a top 50 is just a find query result. F3 is therefore the entry point for an unknown name: a misspelt or partial name (noton) still returns candidates through the GitHub search.

Rescope (owner 2026-11-29): the convenience step before add. toolbox find QUERY searches GitHub with the managed gh, prints candidates as JSON (licence, last push, archived, owner, stars) and, after the person approves through bashy approve (Sprint 745), runs bashy toolbox add on the chosen address; F2 detection decides tool, skill or MCP server. No effects granted on add. Verification: a fake gh fixture returns candidates; no add happens without an approval record; the added record carries the fetched commit. Not in MVP: the deeper evaluation below (install-script, hook and injected-instruction scan, bashy vuln), sources other than GitHub, ranking.

--- original F6 ---
Delivery (owner ruling 2026-11-29): a custom command under bashy/examples, a Bash# skill-script with a Go fence and its own go.mod where it needs Go, registered with bashy commands add; every tool it reaches stays external (executed or connected, never linked into bashy); no change to core Go unless the example cannot do it, and then stop and ask first. Problem: when an agent needs a capability bashy does not have, nothing takes it from the need to a registered command; the person must find a repository, judge it and add it by hand. Code inspected 2026-11-29 at bashy 41d2d05c: the pieces exist separately. Search: the managed gh client and bashy search. Evaluation: bashy vuln runs pinned govulncheck, osv-scanner and grype over a path, and bashy skill add has a verified-admission gate; nothing inspects a fetched repository for install scripts, hooks or instructions aimed at the agent. Registration: F2 on this sprint. Approval: bashy approve from Sprint 745. Behaviour: one agent-directed skill-script under bashy/examples, composing existing verbs in three steps. Search: the F5 alias list first, then GitHub, returning candidates with licence, last push, archived flag and owner. Evaluate: fetch the candidate at one commit into a scratch directory and never execute it; run bashy vuln; report install and post-install scripts, hooks, commands a skill would run, network and credential use, the environment variables named, and text in skill files that instructs the agent beyond the stated purpose; print one JSON verdict of pass, ask or refuse with the reasons. Register: run the F2 add at the evaluated commit with no effects granted, only after the person approves through bashy approve; an owner may pre-approve a stated policy, and every override is logged. Depends on F2 and F5. Verification: fixture repositories, one clean, one with a post-install script, one with a known vulnerable dependency and one whose skill file carries an injected instruction, each getting the expected verdict; no registration happens without an approval record; the registered record carries the evaluated commit. Not in MVP: a new core command, sources other than GitHub, reputation scoring, any claim that a pass verdict proves a repository safe.
