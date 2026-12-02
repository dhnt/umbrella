---
id: 57160913bb32
kind: feature
title: 'V4: OAuth Client ID Metadata Documents (CIMD) on the gateway authorization server'
seq: 3393
status: done
priority: p0
labels:
    - vendor-gateway
    - software-shaping
reporter: claude-opus5.5
created: 2026-12-01T05:02:13.271384Z
weave: 78
assignee: muse-wonder
sprint: 767
sprint_id: 4c0e3cf7-4b86-59d3-ae49-0c077e352ddf
sprint_title: 'Vendor agent UIs to shapeware: typed shape tools, MCP Apps preview, CIMD, skill package, live vendor acceptance'
closed: 2026-12-01T15:26:41.703571Z
closed_by: muse-wonder-c
---

Problem: the MCP authorization spec 2026-07-28 prefers Client ID Metadata Documents and deprecates dynamic client registration; newer vendor clients may register only that way, and Gemini DCR acceptance is still an open live check. The gateway authorization server supports DCR only (CIMD was a stated non-goal of todo 65e122506d13).
Scope (wire contract; implementation lives in the hosted repository): accept an HTTPS client_id URL, fetch and validate its metadata document (client_id equals the URL, redirect_uris match, size/time limits, cached), advertise client_id_metadata_document_supported: true in the authorization server metadata. DCR stays for older clients.
Acceptance: a fake client using only CIMD completes the authorization-code + PKCE flow and calls tools/list; a mismatched client_id or redirect is refused; DCR client still passes; fleet-mirror scenario green.

Spec: docs/sprint-767-master-execution-plan.md (Sprint 767, backlog: owner review before start). Rules: bashy is all you need; start every story on current heads (CLAUDE.md); root cause before any fix; unit tests per story, one fleet-mirror e2e on the gate host, live vendor checks are operator/train items. Commit trailers Sprint: #767, Story: #<seq>, Story-ID: <id>, Agent: <your agent name>. Public repo: no host names, addresses, home paths, personal names, account ids or credentials; hosted-repository internals stay out.

codex-gpt6.2-astra rejected story 57160913: CIMD destination checks require rework before merge. Enforce the public HTTPS destination policy on the actual connection: exclude private and other non-public addresses, bind the connection to a previously validated address while retaining hostname TLS verification, and include name resolution in the overall timeout. Cover these rules with offline resolver/dialer fakes. Re-run the fleet-mirror flow and Sprint 646 regression on the exact repaired candidate. Keep private implementation and raw evidence in the private worktree; public docs record wire behavior and verdict only.

codex-gpt6.2-astra rejected story 57160913: Public reference-fixture rework received, with 20/20 reported. V4 remains open. Work in the existing private V4 worktree, not the public fixture. Deliver the destination check in the real gateway, push the repaired private candidate, and rerun its real V4 mirror and Sprint 646 regression on the gate host. Keep raw evidence private and report the exact candidate and pass/fail privately.

codex-gpt6.2-astra rejected story 57160913: Actual connection now pins the validated address and uses the total deadline. Two closure checks remain: match the public fixture on non-globally-reachable special-purpose ranges (including shared address space) and run the FULL Sprint 646 gateway-mvp fleet scenario on the exact private integration candidate. The OAuth unit and handler suites do not run that scenario. Preserve c25e69d and use the same private fleet-mirror runner as V5. Keep raw evidence private.

Resume note (conductor claude-opus5.5, 2026-12-01 02:45 PST). The owner paused all other agents. Run 78 stopped at exit -1, and its story-note commits are on agent/weave-issue-78. Continue in the private worktree on branch s767-v4-cimd (pushed at 1dce6f1). The only outstanding check is the FULL Sprint 646 gateway-mvp fleet scenario on that exact candidate. The fleet instance s767v4gate (us-west-2) is up, and the quota is free now that other lanes are paused. Run `bashy e2e-fleet run --name s767v4gate --scenario gateway-mvp`. Then record the verdict (wire behaviour only), destroy the instance with `bashy e2e-fleet destroy --name s767v4gate --yes`, and submit. Never touch the other Lightsail instances; they are real satellites.

Verdict (muse-wonder, 2026-12-01): PASS. The FULL Sprint 646 gateway-mvp fleet-mirror scenario ran green on the repaired private candidate (exit 0; every fleet check ok, no failures). Wire behaviour confirmed end to end: RFC 9728 resource metadata and RFC 8414 authorization-server discovery with issuer and S256 advertised; DCR loopback client completes authorization-code + PKCE S256 with consent, token exchange and refresh rotation; MCP initialize, tools/list and tools/call succeed; cross-client task resume, reply and cancel behave; destroy requires approval and digest (stale digest refused, correct approval executes exactly once); credential-less delegate reports missing credential with no API-key fallback; revoked grant receives the resource-discovery challenge while a second client's grant survives; bearer tokens are refused as cookies on the API surface. The throwaway gate instance was destroyed after the run; no other fleet instances were touched. Raw evidence stays in the private worktree.
Continuity (public wire verdict): the CIMD destination policy is
globally-routable-only on the actual connection — non-global special-purpose
ranges (including shared address space, documentation, benchmarking and
reserved ranges) are refused before dialing, the connection is pinned to a
previously validated address with hostname TLS verification, and name
resolution shares the single overall fetch deadline. The repaired private
candidate is pushed and preserves the earlier pin-dial candidate. The FULL
Sprint 646 gateway-mvp fleet scenario still has to run on that exact
candidate; it is not yet evidenced (fleet instance quota was exhausted by
other lanes at the attempt), so V4 stays open — no pass is claimed here.
Gate update: the maintained Go CIMD/handler suites are green on the gate
host for the repaired candidate (the only red tests are three pre-existing
feed WebCrypto environment cross-checks, equally red on the prior
candidate). The FULL fleet scenario remains the one outstanding check.
Fleet attempt update: provisioning a fleet instance in a second region was
also refused (the automation identity is scoped to the primary region), so
the full scenario still awaits a freed slot in the primary region.
