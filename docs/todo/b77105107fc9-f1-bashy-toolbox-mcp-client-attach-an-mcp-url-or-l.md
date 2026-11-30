---
id: b77105107fc9
kind: feature
title: 'F1: bashy toolbox MCP client — attach an MCP URL or local command, list and call its tools, proxied through bashy mcp serve'
seq: 892
status: done
priority: p1
labels:
    - mcp
reporter: claude-fable5.2
created: 2026-11-29T11:22:01.697264Z
assignee: codex-gpt6.2-sol
sprint: 756
sprint_id: 7890e2f6-a70b-5111-9008-9ca57a43d8eb
sprint_title: 'bashy front door: any popular MCP server, skill or tool through one toolbox'
closed: 2026-11-30T04:14:53.921436Z
closed_by: claude-opus5.5
---

BUILD BRIEF (conductor, 2026-11-29). You are the builder (shapeware stage 3, kb runbook shapeware-source-from-spec): build from the spec folder bashy examples/toolbox (spec v0.3, CONTRACT.md + features.yaml + SKILL.md + dag.md) and the judge only. Step 0: bashy conform spec check examples/toolbox — the five example-unreferenced findings are a known judge gap (conform story C0), read them as no defect. Deliver toolbox.bsh (Bash# skill-script, Go fence and go.mod where Go is needed), bin/toolbox (the launcher the contract finds on PATH), and register.sh (dag install). The judge: cd examples/toolbox && bashy conform run CONTRACT.md --dir . --fresh-home --path ./bin. The fixture MCP server is bashy mcp serve --tools echo; bashy's Go MCP SDK (github.com/modelcontextprotocol/go-sdk) is the client library to reuse.
F1 SCOPE: the offline core — add NAME -- CMD (attach a local MCP server), list, grant, call, rm, the registered command (bashy NAME), bashy mcp serve pickup, and toolbox serve NAME (stdio-to-HTTP bridge, one child for all sessions). Done when assertions T-01, T-02, T-03, T-04, T-05, T-10, T-11, T-12, T-13 and T-14 PASS (the others belong to F2 and F3 and may fail). Not in F1: address detection, service units, find.
Commit rules: commit in the bashy repo only, under examples/toolbox/; every commit carries the trailers Sprint: #756, Story: #<this story seq>, Story-ID: <this story id>, Agent: <your binding> (the commit-msg hook is fail-closed); the example has its own go.mod (module github.com/qiangli/bashy/examples/toolbox), build and test it with GOWORK=off; no change outside examples/toolbox and no change to core Go (stop and ask the conductor on the conductor.756 bus); never edit CONTRACT.md, features.yaml, dag.md or examples/repos/ (the spec, owner-reviewed); run targeted tests only, no full bashy suites on this machine.

Owner rulings 2026-11-29 (docs/sprint-756-master-execution-plan.md): a tool is an app — a locally run tool becomes a bashy service unit (supervisord keeps it up) with expose.app + require_login, and is shared with members through the existing outpost apps share list, one share per tool, enforced by the outpost proxy; a member attaches it via bashy toolbox add NAME -- bashy mcp connect URL. F1 adds bashy toolbox serve NAME: a stdio-to-streamable-HTTP bridge holding one child process for all sessions, so server state survives between calls. Verification adds: two sequential HTTP sessions through the bridge hit the same child.

Rescope (owner 2026-11-29, docs/sprint-756-master-execution-plan.md): one example command, bashy toolbox (add ADDRESS | add NAME -- CMD | list | call NAME TOOL [JSON]); the agent connects only to bashy mcp serve, whose default profile serves the registered commands, so attached servers are proxied with no core change. F1 delivers add for an MCP endpoint URL or a local server command, list and call; an attached server is a registered command whose body is bashy toolbox call NAME. Not in MVP: OAuth browser flows (bearer token from the secret store only), resources, prompts, one MCP tool per upstream tool.

Delivery (owner ruling 2026-11-29): a custom command under bashy/examples, a Bash# skill-script with a Go fence and its own go.mod where it needs Go, registered with bashy commands add; every tool it reaches stays external (executed or connected, never linked into bashy); no change to core Go unless the example cannot do it, and then stop and ask first. Problem: bashy serves MCP but cannot consume a third-party server, so 18 of the top 50 MCP servers (Figma, Atlassian, Notion, Linear, Sentry, Datadog and others) have no route. Code inspected 2026-11-29 at bashy 41d2d05c: the only clients are satellite-bound (internal/agentos/mcp_connect.go:154, which bridges stdio to a satellite site URL) and help or hash probes (skillhelp.go:388, mcp_site.go:735, yoke mcp/policy.go:280); outpost cmd/outpost/mcpclient.go dials only its own daemon. The Go MCP SDK and its streamable HTTP client transport are already dependencies. Behaviour: add a server by name with a URL or a local command; list its tools; call one with JSON output; tokens come from the secret store, never from a config file; each tool carries declared effects and honours dry-run. The example takes a name that does not collide with the shipped mcp verb, and an attached server is recorded as an ordinary registered command whose body calls the example, so no second registry and no new registry field is needed. Verification: unit tests against an in-process fake server over both transports; a call without a granted effect is refused. Not in MVP: OAuth browser flows beyond what one real server needs, resources and prompts.
