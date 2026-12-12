---
id: 2139df8a0733
kind: bug
title: 'bashy nft: -a (handles) refused; netavark and agents use it (GNU nft documents -a/--handle)'
seq: 4181
status: todo
priority: p0
labels:
    - yoke
    - nft
    - applet
created: 2026-12-12T14:35:14.989612Z
sprint: 847
sprint_id: 11c7a64d-b824-508e-9e0c-bfde8db7e5e7
sprint_title: 'Inherited test failures: bash Bash# Go-interop suite and bashy pre-existing reds, all green'
---

Found by the Sprint 847 networking worker (5e9269548e4a). Applet-flag rule: a legitimate flag refused is top priority; fix in yoke cmds/nft with a test per flag against nft(8)'s documented behaviour (-a/--handle on list output). Also: nft -j list reports chain handles as 0; give real handles.
