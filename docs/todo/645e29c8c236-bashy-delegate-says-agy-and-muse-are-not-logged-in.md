---
id: 645e29c8c236
kind: task
title: bashy delegate says agy and muse are not logged in with a subscription while weave fleet --probe confirms both (smoke token) and sprint assign runs them
seq: 3643
status: todo
created: 2026-12-05T04:51:45.796611Z
---

Seen 2026-12-04 by the Sprint 791 conductor: bashy delegate --agent agy-gemini4-carbon --read-only and --agent muse-wonder --read-only both fail 'delegate: <tool> is not logged in with a subscription; log in with the vendor CLI (no metered fallback)' minutes after 'bashy weave fleet --fleet <same> --probe' reported USABLE and weave runs of muse completed. The two auth checks disagree; the error's fix (log in) is not actionable when the login works for weave. Evidence: ~/.bashy/sprint-evidence/791/review/*.txt on the dev box.
