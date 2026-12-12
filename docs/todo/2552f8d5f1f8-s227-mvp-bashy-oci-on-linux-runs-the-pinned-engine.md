---
id: 2552f8d5f1f8
kind: bug
title: 'S227 MVP: bashy oci on Linux runs the pinned engine, never the host''s; the airgap gate runs unscrubbed on the gate host'
seq: 4164
status: todo
priority: p0
labels:
    - bashy
    - oci
    - release
created: 2026-12-12T12:27:22.267761Z
sprint: 227
sprint_id: cc25b800-fc53-5591-affd-5068d8bb3c26
sprint_title: 'Bashy is all you need — a simple offline bashy image: download bashy, bashy image build, bashy podman run your Bash# script with --network=none, on every OS'
---

Owner 2026-12-12: anything depending on the mercy of a system is unreliable and not repeatable. Sprint 227 closed with a gate that scrubbed podman/docker off PATH because a host podman would win; on a host with a system podman, bashy oci ran the distro's Podman 4.9.3 (Sprint 838 image roll). The gate (airgap-image.yml) failed on every tag rc.23-rc.28 and stopped running.

MVP:
M1 bashy oci/podman on Linux uses the pinned podman-static (v6.1.2, sha-pinned, with netavark and bashy's nft helper) by default; a host podman only with BASHY_PODMAN_SYSTEM=1; errors name the fix. macOS/Windows keep host-first (machine VM) - follow-up.
M2 the airgap gate runs on the gate host with the host podman present (no PATH scrub) and the doc rows match (sf, slack drift).
M3 acceptance: Sprint 838's official build-image roll (tools/bashy-build/build.sh via bashy oci) on the gate host with a system podman installed and no /usr/sbin on PATH.
