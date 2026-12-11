---
id: eecbace9c474
kind: bug
title: 'First install cannot register the default commands offline: bashy-defaults fetches the release source, so a fresh machine without the fetch has no starter commands (bashy club: command not found)'
seq: 4073
status: done
priority: p1
labels:
    - starters
    - install
created: 2026-12-11T07:48:35.078511Z
assignee: claude-fable5.2-s837
sprint: 837
sprint_id: f5467ac6-d791-57fd-bfcf-f2cd3bff78f5
sprint_title: 'Every shipped starter works as designed and advertised: start, create, shape, share, today (six starters, one evidence record)'
closed: 2026-12-11T09:14:50.48149Z
closed_by: claude-fable5.2-s837
---

Found by the Sprint 837 six-starter run on the gate host, 2026-12-10 (hosted-starters e2e at bashy 225928d1, evidence /srv/s837/hse/evidence-234722.log, row starter=all step=defaults FAIL). In a fresh home, offline, the first-install defaults step fails: 'bashy src fetch bashy failed ... clone failed: Get https://github.com/.../info/refs'. Without it no starter command exists ('bashy: club: command not found', exit 127, for all six). The binary already carries the examples (internal/agentos/adapterembed), so the registration should not need the network. Root cause to confirm at source before any fix: selfInstallDefaults and examples/defaults/bashy-defaults.bsh resolve the defaults from a fetched source pin instead of the embedded copy. Expected: a first install, and bashy-defaults apply, register the default commands from the binary's own embedded copy when the source fetch is unavailable, and say so; when neither is possible the error names the cause and the next command. Online installs are not known to be affected (not run here). Until fixed, the six-starter rows run the starters from source and say so in each row.
