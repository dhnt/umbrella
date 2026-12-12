---
id: 7c5c88364653
kind: bug
title: 'bashy nft: netavark rules mismatch (ip saddr in inet tables lacks the meta nfproto ipv4 guard; base rules programmed twice because netavark''s existence check does not recognise nft -j list output)'
seq: 4182
status: done
priority: p1
labels:
    - yoke
    - nft
    - oci
created: 2026-12-12T14:35:15.483198Z
assignee: claude-opus5.5-s838
sprint: 847
sprint_id: 11c7a64d-b824-508e-9e0c-bfde8db7e5e7
sprint_title: 'Inherited test failures: bash Bash# Go-interop suite and bashy pre-existing reds, all green'
closed: 2026-12-12T16:30:35.183321Z
closed_by: claude-opus5.5-s838
---

Found by the Sprint 847 networking worker (5e9269548e4a): in the inet netavark table, ip saddr matches are emitted without meta nfproto ipv4, so IPv6 packets can match; netavark re-adds its base rules because bashy's nft -j list output is not what its existence check expects. Fix in yoke pkg/nft and cmds/nft; tests from netavark's recorded transactions; gate-host proof with the pinned podman.
