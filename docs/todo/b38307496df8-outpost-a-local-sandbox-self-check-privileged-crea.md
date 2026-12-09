---
id: b38307496df8
kind: feature
title: 'outpost: a local sandbox self-check (privileged create refused) so tier3''s denial probe needs no venue and measures the candidate'
seq: 3861
status: done
priority: p0
labels:
    - release
    - qa
    - sandbox
created: 2026-12-09T00:40:17.206074Z
assignee: claude-opus5.5
sprint: 816
sprint_id: 6986b26b-dd96-57e0-a10b-58a6609e2f36
sprint_title: 'today, wave 3: chat by intent, shopping, tasks on today'
closed: 2026-12-09T08:27:39.160544Z
closed_by: claude-opus5.5
---

Blocks promoting bashy rc.48 (2026-12-08). The tier3 denial probe (cloudbox docs/tier-smoke.dag.md) needs an outpost whose loopback serves the sandbox app: the paired outpost gates it on tunnel ingress (7894b2b) unless restarted with OUTPOST_INGRESS_TRUST_LOOPBACK=1; an unpaired outpost never publishes it; the local app proxy takes only the login cookie (c4e9c27). On the macOS QA host the running outpost is another live setup (old build) that must not be restarted, so the probe never measured the candidate's outpost (rc.47's PASS included). Fix: CLI first, e.g. 'outpost sandbox check --json', which builds the candidate's sandbox filter in-process against the host's podman socket and attempts a privileged create (must be refused) and a plain create (must be allowed, then removed); MCP comes free. tier3 calls it on the candidate binary. Kit side already reports the venue cause (cloudbox 865a8f25).

Root cause (tier3 sandbox denial): venue and candidate provenance. The earlier PASS exercised the incumbent daemon. Source history brackets the two route constraints at outpost 7894b2b (private tunnel ingress) and c4e9c27 (MCP bearer does not admit the local app proxy). Cloudbox 865a8f25 diagnoses the unavailable denial venue. The sandbox filter itself still rejects privileged requests. The missing product entry point is a venue-free check of the candidate filter. Verified by inspecting the release probe and auth history; the live QA lane was not rerun from the dev box.
