---
id: 4f0c1c347b5e
kind: feature
title: 'F3: proof run, add the most-installed skills and plugins by address and repair what fails'
seq: 894
status: todo
priority: p2
labels:
    - mcp
reporter: claude-fable5.2
created: 2026-11-29T11:22:02.328301Z
sprint: 756
sprint_id: 7890e2f6-a70b-5111-9008-9ca57a43d8eb
sprint_title: 'bashy front door: any popular MCP server, skill or tool through one toolbox'
---

Delivery (owner ruling 2026-11-29): a custom command under bashy/examples, a Bash# skill-script with a Go fence and its own go.mod where it needs Go, registered with bashy commands add; every tool it reaches stays external (executed or connected, never linked into bashy); no change to core Go unless the example cannot do it, and then stop and ask first. Problem: F2 is unproven until real repositories pass through it, and the claim that an added tool works the same on any host is unproven until it is run on each. Code inspected 2026-11-29 at bashy 41d2d05c: bashy skill add already accepts a folder, a skill record, an HTTP(S) site, a skill index or a SKILL.md URL behind a verified-admission gate, so the skill and plugin cases of F2 route to it and this story adds no mechanism. Behaviour: run the F2 add on the source repositories of the ten most-installed skills and the five most-installed Claude plugins (frontend-design, superpowers, code-review, context7, skill-creator and the rest of the comparison list); repair only what the detector, the gate or the importer gets wrong. Run it on Windows (native), macOS and Linux, each from a fresh host with a new home directory and nothing but the bashy candidate installed, Windows first; a repository that adds on one system and fails on another is a failure, not a degraded pass. Use the source repository address, never a Vercel-run directory. Depends on F2. Verification: per operating system, an admission report and a recorded licence per repository and a list of the ones refused with the reason; the three lists of added and refused repositories match by name, and the registered records carry the same commit on all three; the run happens on the test hosts, not the dev box. Not in MVP: rewriting any skill, a marketplace browser, other operating systems or architectures.
