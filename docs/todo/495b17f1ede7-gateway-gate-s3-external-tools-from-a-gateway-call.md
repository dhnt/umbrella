---
id: 495b17f1ede7
kind: feature
title: 'Gateway gate S3: external tools from a gateway call run only under bashy contain in an owner-allowed workspace'
seq: 3905
status: done
priority: p0
labels:
    - security
    - gateway
    - mcp
created: 2026-12-09T19:31:21.55648Z
assignee: claude-opus5.5-s822
sprint: 822
sprint_id: c9b5c298-aab3-5908-9b31-96f5dabe548f
sprint_title: Vendor assistants reach outpost tools (TaaS) and today push
closed: 2026-12-10T03:04:28.911015Z
closed_by: claude-opus5.5-s822
---

S3 of 87d3f426: external tools from a gateway call run only under bashy contain.

Under the gateway cap a program outside bashy (go, cargo, python, node, npm, make with a toolchain, ...) is refused by S1. Allow it only wrapped as `bashy contain --net deny --dir WORKDIR --` (internal/agentos/contain*.go; the @contain decorator already re-executes every external child this way):
- WORKDIR must be inside a workspace the owner allowed (a list in the same defaults/data as the S1 group table; weave workspaces qualify); never home; anything else refused with the fix (add the workspace to the list).
- Package caches (Go module cache, npm, pip, cargo, uv) mounted read-only (--ro).
- A call that needs the network is answered gated (approval), not run with network.
- Backends as contain has them: macOS native Seatbelt, Linux bashy's image; where contain cannot enforce (Windows) the call fails closed (125) with the reason.
Acceptance (macOS native backend on this machine, no podman): a gateway call runs `go test ./...` in an allowed workspace and passes when modules are cached; a contained python -c that removes a file outside WORKDIR fails and the file survives; WORKDIR = home is refused; a build needing network is gated.
Parent story 87d3f426 (owner decisions 2026-12-09). Depends on S1 4249de2d (gateway subshell, group table, no PATH). Constraints: bashy only; never change the sh, coreutils or bashsharp pins; local terminal and local MCP stdio unchanged; refusals name the cause and the fix; targeted go tests only; no containers or podman on this machine; do not merge or push to main.
