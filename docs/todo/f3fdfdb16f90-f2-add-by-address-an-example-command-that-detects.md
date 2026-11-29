---
id: f3fdfdb16f90
kind: feature
title: 'F2: add by address, an example command that detects what a repository offers and registers it'
seq: 893
status: todo
priority: p1
labels:
    - mcp
reporter: claude-fable5.2
created: 2026-11-29T11:22:02.007763Z
sprint: 756
sprint_id: 7890e2f6-a70b-5111-9008-9ca57a43d8eb
sprint_title: 'bashy front door: any popular MCP server, skill or tool through one toolbox'
---

Delivery (owner ruling 2026-11-29): a custom command under bashy/examples, a Bash# skill-script with a Go fence and its own go.mod where it needs Go, registered with bashy commands add; every tool it reaches stays external (executed or connected, never linked into bashy); no change to core Go unless the example cannot do it, and then stop and ask first. Problem: a popular tool with public source still needs a hand-written record before bashy can run it, so the front door would need a hand-built catalogue. Code inspected 2026-11-29 at bashy 41d2d05c: bashy commands add takes only NAME with --set paths or a YAML record file, and exactly one of exec, download or script; there is no URL operand and no field naming an MCP server (commands schema). The pieces to route to exist: download.github with a per-platform sha256, bashy skill add for a folder, URL or skill index behind the admission gate, the module-version build from Sprint 754, and the pinned npx and uv toolchains. Behaviour: given a repository address, detect in a fixed order a SKILL.md, a Claude plugin manifest (its skills and MCP servers; hooks ignored), an MCP server manifest, release binaries, a go.mod, or a package.json bin or pyproject script, and register the result by calling the existing bashy commands add and bashy skill add; an MCP server becomes a registered command whose body calls the F1 example. Record the commit and artifact hash fetched, the licence file found and the environment variables the manifest names; grant no effects until the person grants them; --dry-run prints the detected record without registering. A repository with no manifest is refused with a pointer to bashy shape, where an agent proposes a record and the person approves it. Depends on F1 for the MCP server route. For a Node or Python tool, the add resolves the declared runtime range against the supported runtime set and installs the tool's dependencies then, so the first call does not download anything; a tool whose range falls outside the set is refused with the range it needs. When a repository offers several routes, prefer a hosted MCP endpoint, then a release binary, over a package that needs a runtime. Verification: table tests over fixture repositories, one per detection case plus the no-manifest refusal; a registered command run without a granted effect is refused; the pinned commit is in the record; a fixture with a package route makes no network request on its first call after the add; a fixture outside the supported set is refused with its range; a fixture offering both a binary and a package registers the binary. Not in MVP: automatic updates, version ranges, registries other than a git address, judging licences, repairing a tool that fails to build (a patched tool is no longer the evaluated commit; refusals are the input for a later decision).
