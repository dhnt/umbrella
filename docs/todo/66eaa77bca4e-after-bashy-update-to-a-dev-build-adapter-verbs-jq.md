---
id: 66eaa77bca4e
kind: bug
title: After bashy update to a dev build, adapter verbs (jq and others) keep the old source checkout's behaviour
seq: 3711
status: done
priority: p1
labels:
    - update
created: 2026-12-05T18:08:50.362568Z
---

Seen 2026-12-05 by the director: after `bashy update` to 3f7b5ed the installed binary still refused `jq --argjson` until `bashy src upgrade bashy 3f7b5edde557`. Cause (read at source): jq and the other verbs in bashy internal/agentos/adapter_dispatch.go adaptedVerbs (optional/, toolchain/, yoke/ folders) are adapters built on demand from the host source checkout $BASHY_HOME/src/bashy, not code in the installed binary. So by design their behaviour follows the checkout, and refreshSrcPinForAdapters keeps the checkout at the binary's release. Since todo 4d45f9f5 (bashy 0afcd8ea), the refresh moves the checkout only for a stamped release, BASHY_SRC_COMMIT, or a commit reachable from the checkout's LOCAL origin default branch (no fetch). A dev build newer than the checkout's last fetch is refused with a notice, the accepted limitation recorded on 4d45f9f5, so adapters keep running the old checkout's code. Fix to choose: `bashy update` refreshes the checkout to the commit it installs (it knows that commit is on main), or the refresh fetches origin once before the reachability check; either way the notice stays the fallback. Not a defect of the guard's purpose; a gap in the update flow.
