---
id: 590b9a52c496
kind: feature
title: 'zcode is the GLM tool: install and run zcode (Z.ai/GLM), GLM bindings default to zcode; opencode repositioned for general use and local models'
seq: 4185
status: assigned
priority: p1
labels:
    - fleet
    - zcode
    - opencode
created: 2026-12-12T14:39:40.262848Z
assignee: codex-gpt6-sol
sprint: 847
sprint_id: 11c7a64d-b824-508e-9e0c-bfde8db7e5e7
sprint_title: 'Inherited test failures: bash Bash# Go-interop suite and bashy pre-existing reds, all green'
---

Owner 2026-12-12: support zcode (the tool from Z.ai/GLM) and reposition opencode for general use and local models; GLM should use zcode unless otherwise requested or stated.

State today: zcode is registered (yoke pkg/fleet/baseline/tools/zcode.yaml; agents zcode-glm-5.3, zcode-glm-5.3-flash, zcode-deepseek-v4-pro, zcode-bedrock-glm-5; weave default fleet; bashy zcode shortcut) but not installable: no pinned download (tool notes 'source-built installation is intentionally a follow-up'), no binary on the dev host (todo c732681ad538), no install-agent support, no ZCODE_API_KEY wiring from the stored GLM key.

Scope:
1. yoke: zcode provisioned like the other agent CLIs: a pinned release per platform (version + sha256, binmgr) from Z.ai's official release, or a source build from its open-source repo if no release asset exists; refuse unpinned platforms.
2. yoke: GLM routing: a GLM model request (glm:<model>, 'glm', and GLM in rosters/defaults/docs) resolves to the zcode bindings by default; the opencode-glm bindings stay available only when asked for explicitly. opencode is repositioned for general use and local models (rosters, display text, docs).
3. bashy: install-agent zcode (skills ~/.zcode/skills, instructions ~/.zcode/AGENTS.md, MCP ~/.zcode/cli/config.json mcp.servers, as zcode.yaml's integration block says), with --check and --uninstall like the others.
4. Key: ZCODE_API_KEY resolves from the stored GLM key (secret, never printed).
Acceptance: bashy weave fleet --fleet zcode-glm-5.3 --probe is USABLE on the dev host; install-agent zcode --check passes; a glm request picks zcode; tests per change; closes c732681ad538.
