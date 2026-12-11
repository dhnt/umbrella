---
id: 0329dc30469d
kind: bug
title: 'cloudbox e2e gateway-mvp: harness times out waiting for sat-blue to report its host index (win2), pre-existing'
seq: 4034
status: todo
priority: p1
labels:
    - e2e
    - cloudbox
    - satellite
created: 2026-12-10T21:37:41.668953Z
---

Found by the Sprint 832 hosted release train (2026-12-10, gate host). E2E_SCENARIO=gateway-mvp fails in fleet.wait_host_index (the fleet harness wait step, 660 s): '[e2e] FAIL harness (timed out waiting for sat-blue reports its host index (win2))', after all earlier checks pass. Reproduced 3x on the hosted candidate; control runs fail identically on the live hosted release and with bashy/yoke/coreutils/outpost siblings at the rc.49 pins (92fb232f/131464e7/2daaaa06/c52662e8), so neither the cloudbox train nor bashy rc.50 caused it. Last recorded green: an earlier hosted release (254 checks); the release after it failed later (V12 solo approve, todo ffa9966f). Root cause not yet identified: next, find when the satellite full sync stopped reporting the win2 attachment (satellite host index path, the e2e fleet decl for win2, or the venue's Windows peer), bisect from that last green hosted release, classify product/test/environment.
