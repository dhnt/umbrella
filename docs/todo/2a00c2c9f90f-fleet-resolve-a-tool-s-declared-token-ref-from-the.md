---
id: 2a00c2c9f90f
kind: task
title: 'fleet: resolve a tool''s declared token_ref from the vault by name when the host has no secrets.map binding'
seq: 3489
status: done
priority: p2
created: 2026-12-03T02:43:58.149316Z
---

Found 2026-12-02 (Sprint 772 follow-up). The claude tool asset declares `token_ref: claude-code-oauth-token`, and the
fleet's own error says "no subscription credential for vault ref claude-code-oauth-token". But
fleet.PrepareWorkerEnv -> secrets.ResolveAgentKey only finds it through the process env or a host secrets.map line
(CLAUDE_CODE_OAUTH_TOKEN=@claude-code-oauth-token). Without that line, a host where the owner ran `claude
setup-token` and `bashy secret set claude-code-oauth-token` still reports the worker missing. Workaround applied on the
dev box: the host binding line.

Proposed general fix (yoke pkg/fleet, small): when a tool declares a token_ref and ResolveAgentKey finds nothing,
look up the vault entry named exactly the token_ref (same path and offline cache as `bashy secret env`) and project
it under the tool's env name. api_key_ref keeps the binding walk: model refs are catalog-standard names that hosts bind
under their own vault names, but token_ref IS the vault name by the asset's contract. Tests: no env, no binding,
vault has the ref -> resolved; binding present -> binding wins; nothing anywhere -> the same missing error. Then the
pin move into ycode and bashy (full checklist).

## Done (2026-12-02)

yoke 61f550f3: secrets.ResolveTokenRef (env, then host binding, then the implicit binding <REF_AS_ENV>=@<ref> through
the same vault / offline-cache path), used by fleet.PrepareWorkerEnv. Model api_key_refs keep the strict walk. Tests in
pkg/secrets (by-name, binding wins, env wins, absent, api_key_ref unchanged). Pin move: ycode 778b164f, bashy c3f4d011
(root/custom/optional/yoke modules, genie replace, src_mount). Gate host lane1: vet ok, pin-agreement ok,
agentos Delegate/Fleet/Worker/Auth/Secret ok. Ships to a host with `bashy update` / the next release.
