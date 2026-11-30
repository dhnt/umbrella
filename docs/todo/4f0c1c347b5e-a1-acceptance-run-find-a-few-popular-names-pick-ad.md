---
id: 4f0c1c347b5e
kind: feature
title: 'A1: acceptance run — find a few popular names, pick, add and call them on fresh hosts; two-agent and share checks'
seq: 894
status: done
priority: p2
labels:
    - mcp
reporter: claude-fable5.2
created: 2026-11-29T11:22:02.328301Z
assignee: claude-opus5.5
sprint: 756
sprint_id: 7890e2f6-a70b-5111-9008-9ca57a43d8eb
sprint_title: 'bashy front door: any popular MCP server, skill or tool through one toolbox'
closed: 2026-11-30T21:39:26.854641Z
closed_by: claude-opus5.5
---

EARLY FINDINGS (conductor smoke after F2, 2026-11-29, dry runs): github.com/github/github-mcp-server detects as kind mcp, route registry-remote, commit pinned, licence LICENSE — ok. github.com/anthropics/skills is REFUSED: a skills collection (skills/<name>/SKILL.md, plugin marketplace convention) is not detected — repair in F2 detection. A github.com .../blob/.../SKILL.md URL is REFUSED (fetched the HTML page, 'missing YAML frontmatter'): follow the convention and read the raw file — repair in F2 detection.

Host order (owner 2026-11-29): Windows native first, then macOS, then Linux; all three required, each a fresh host with a new home and only the candidate installed; a name that adds on one OS and fails on another is a failure.

Owner ruling 2026-11-29: no top-50 list or alias file is kept. A person asks for a name (say, notion), toolbox find searches GitHub, the person picks one, toolbox add registers it; a top 50 is just a find query result. A1 replaces the top-50 dry run and alias data: toolbox find for a handful of names spanning the kinds (an MCP server such as notion, a skill, a release-binary CLI, a Node or Python package), pick one each, add and call it; refusals recorded with the reason.

Owner rulings 2026-11-29 (docs/sprint-756-master-execution-plan.md): a tool is an app — a locally run tool becomes a bashy service unit (supervisord keeps it up) with expose.app + require_login, and is shared with members through the existing outpost apps share list, one share per tool, enforced by the outpost proxy; a member attaches it via bashy toolbox add NAME -- bashy mcp connect URL. A1 adds the share check in the sandbox with fake accounts: the owner adds and shares one tool; a member on another outpost attaches and calls it; an unshared member is refused; the tool survives a restart of its unit.

Two-agent check (owner goal 2026-11-29): agent B is connected to bashy mcp serve before agent A runs bashy toolbox add; B sees the new tool via tools/list_changed (existing watchMCPRegistered) with no restart and calls it; a shell agent runs it as bashy NAME.

Rescope (owner 2026-11-29, docs/sprint-756-master-execution-plan.md): one example command, bashy toolbox (add ADDRESS | add NAME -- CMD | list | call NAME TOOL [JSON]); the agent connects only to bashy mcp serve, whose default profile serves the registered commands, so attached servers are proxied with no core change. A1 merges F3 and F5 (139a0a0d3084): dry run over bashy/examples/toolbox/top50.yaml produces aliases.yaml and the refusal list; real adds on fresh hosts, Windows first; repairs go into F2 detection. Dropped: the proposed runtime-set analysis. This run is the sprint acceptance.

Delivery (owner ruling 2026-11-29): a custom command under bashy/examples, a Bash# skill-script with a Go fence and its own go.mod where it needs Go, registered with bashy commands add; every tool it reaches stays external (executed or connected, never linked into bashy); no change to core Go unless the example cannot do it, and then stop and ask first. Problem: F2 is unproven until real repositories pass through it, and the claim that an added tool works the same on any host is unproven until it is run on each. Code inspected 2026-11-29 at bashy 41d2d05c: bashy skill add already accepts a folder, a skill record, an HTTP(S) site, a skill index or a SKILL.md URL behind a verified-admission gate, so the skill and plugin cases of F2 route to it and this story adds no mechanism. Behaviour: run the F2 add on the source repositories of the ten most-installed skills and the five most-installed Claude plugins (frontend-design, superpowers, code-review, context7, skill-creator and the rest of the comparison list); repair only what the detector, the gate or the importer gets wrong. Run it on Windows (native), macOS and Linux, each from a fresh host with a new home directory and nothing but the bashy candidate installed, Windows first; a repository that adds on one system and fails on another is a failure, not a degraded pass. Use the source repository address, never a Vercel-run directory. Depends on F2. Verification: per operating system, an admission report and a recorded licence per repository and a list of the ones refused with the reason; the three lists of added and refused repositories match by name, and the registered records carry the same commit on all three; the run happens on the test hosts, not the dev box. Not in MVP: rewriting any skill, a marketplace browser, other operating systems or architectures.

--- merged F5 ---
Delivery (owner ruling 2026-11-29): a custom command under bashy/examples, a Bash# skill-script with a Go fence and its own go.mod where it needs Go, registered with bashy commands add; every tool it reaches stays external (executed or connected, never linked into bashy); no change to core Go unless the example cannot do it, and then stop and ask first. Problem: on a fresh host a popular name such as figma ends in command not found, although F2 could add it if the person knew the address. Code inspected 2026-11-29 at bashy 41d2d05c: the command-not-found recommender proposes only bashy command add NAME with no known address. Behaviour: a data file of name to address for the 50 names in the comparison, produced by running the F2 add with --dry-run on each address and keeping those that detect; the F2 example resolves a listed name to its address and nothing is fetched until the person accepts; wiring the shipped command-not-found recommender to the list is a core change and waits for graduation. Deliberate exclusions carry a reason (Vercel by owner rule, Sequential Thinking as not needed). No per-vendor code and no hand-written records. Depends on F2. The generation run also records the runtime range each repository declares (the Node engines field, the Python requires-python field), and the story ends with a proposed supported set of two or three versions per runtime with the count of the 50 each covers. Verification: a table test that every one of the 50 names is an alias or a recorded exclusion; the generation run output is kept as evidence; the recorded ranges and the coverage count are kept with the generation evidence. Not in MVP: names beyond the top 50, refreshing from a ranking site, choosing the supported set without the measured coverage.
