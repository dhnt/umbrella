---
id: 5a13d4e12938
kind: bug
title: 'W4: toolbox find works on a fresh host with no GitHub login; an npm or Python MCP server is detected as kind mcp'
seq: 3365
status: done
priority: p1
labels:
    - mcp
created: 2026-11-30T10:43:16.835933Z
assignee: codex-gpt6.2-sol
sprint: 756
sprint_id: 7890e2f6-a70b-5111-9008-9ca57a43d8eb
sprint_title: 'bashy front door: any popular MCP server, skill or tool through one toolbox'
closed: 2026-11-30T21:39:56.967366Z
closed_by: claude-opus5.5
---

ALSO IN W4: spec v0.7 adds toolbox add ADDRESS --name N (CONTRACT.md 'Choosing the name', T-20). Done when all 20 contract assertions pass.

ALSO IN W4 (A1 Linux 2026-11-30): github.com/makenotion/notion-mcp-server was detected as kind package, route npx, so it registered as a plain CLI command instead of an attached MCP server whose tools can be listed and called. Follow today's convention: a package whose manifest depends on the MCP SDK (package.json dependencies with @modelcontextprotocol/sdk and a bin; pyproject.toml dependencies with mcp and [project.scripts]) is kind mcp, attached as a local server run with npx or uvx (the same attachment F1 makes for NAME -- CMD), pinned to the fetched commit, with the manifest's environment variables recorded for --secret. A package without the SDK stays kind package. Fixture tests for both npm and Python, offline.

BUILD BRIEF (conductor, 2026-11-29). You are the builder (shapeware stage 3, kb runbook shapeware-source-from-spec): build from the spec folder bashy examples/toolbox (spec v0.3, CONTRACT.md + features.yaml + SKILL.md + dag.md) and the judge only. Step 0: bashy conform spec check examples/toolbox — the five example-unreferenced findings are a known judge gap (conform story C0), read them as no defect. Deliver toolbox.bsh (Bash# skill-script, Go fence and go.mod where Go is needed), bin/toolbox (the launcher the contract finds on PATH), and register.sh (dag install). The judge: cd examples/toolbox && bashy conform run CONTRACT.md --dir . --fresh-home --path ./bin. The fixture MCP server is bashy mcp serve --tools echo; bashy's Go MCP SDK (github.com/modelcontextprotocol/go-sdk) is the client library to reuse.
W4 SCOPE (A1 Linux lane 2026-11-30, fresh HOME): toolbox find fails for every query with 'search GitHub: To get started with GitHub CLI, please run: gh auth login ... exit status 4'; it worked on the dev box only because GH_TOKEN is set there. GitHub's public search API answers without a login (https://api.github.com/search/repositories?q=...: 200, lower rate limit). Fix in the toolbox only: use bashy's managed gh when a token or gh login is present (GH_TOKEN, GITHUB_TOKEN or gh auth status ok); otherwise call the public search endpoint over HTTPS directly with the same fields (address, owner, licence, pushed, archived, stars). A rate-limit or network error exits 1 with the API's message. Offline Go tests with an httptest server for the no-login path and the existing fake gh for the logged-in path. Runs after W3 (same file). Verify: GOWORK=off go test ./... .
Commit rules: commit in the bashy repo only, under examples/toolbox/; every commit carries the trailers Sprint: #756, Story: #<this story seq>, Story-ID: <this story id>, Agent: <your binding> (the commit-msg hook is fail-closed); the example has its own go.mod (module github.com/qiangli/bashy/examples/toolbox), build and test it with GOWORK=off; no change outside examples/toolbox and no change to core Go (stop and ask the conductor on the conductor.756 bus); never edit CONTRACT.md, features.yaml, dag.md or examples/repos/ (the spec, owner-reviewed); run targeted tests only, no full bashy suites on this machine.
