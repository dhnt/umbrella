---
id: 5e9269548e4a
kind: bug
title: 'bashy podman (pinned engine, Linux): containers on the default bridge network have no outbound traffic on a WSL2 host'
seq: 4170
status: done
priority: p0
labels:
    - bashy
    - oci
    - network
created: 2026-12-12T13:54:41.134848Z
assignee: claude-opus5.5-s838
sprint: 847
sprint_id: 11c7a64d-b824-508e-9e0c-bfde8db7e5e7
sprint_title: 'Inherited test failures: bash Bash# Go-interop suite and bashy pre-existing reds, all green'
closed: 2026-12-12T17:07:21.770862Z
closed_by: claude-opus5.5-s838
---

Found 2026-12-12 (Sprint 227) on the gate host (WSL2 Ubuntu 24.04, root), bashy 79649476, pinned podman-static v6.1.2 with netavark and bashy's nft helper: from a bridge-network container, curl to a public IP times out, DNS via the host's resolver (WSL's 10.255.255.254) and via 1.1.1.1 both time out. The container's resolv.conf copies the host's. Sprint 530's live proof (default-bridge wget to the Go proxy) evidently does not hold here.

Not on the self-build path any more (the build runs sealed, --network=none, from preloaded inputs), but bashy podman's default networking is broken for every Linux user of the pinned engine.

Root cause first: check net.ipv4.ip_forward, the nft ruleset the helper programmed (masquerade/forward chains for the podman subnet), whether netavark called the helper at all (helper_binaries_dir, BASHY_PODMAN_NFT_HELPER), and the WSL resolver (10.255.255.254 is reachable only from the host namespace: aardvark-dns or a forwarded resolver is needed).

## Root cause (2026-12-12, claude-s847-net)

Environment collision exposing a product gap. The gate host also has a distro podman 4.9.3 on the CNI backend; its bridge `cni-podman0` is up on 10.88.0.0/16 (a stale attachment keeps it). The pinned engine's default network ("podman", `podman0`) took podman's compiled-in default, the same 10.88.0.0/16. The host then had two equal routes; `ip route get <container ip>` answered `dev cni-podman0`, so replies to the container, after un-masquerade, left through the wrong bridge: no egress, no DNS.

Ruled out with evidence: net.ipv4.ip_forward=1; netavark called bashy's nft (helper symlink to bashy, helper_binaries_dir first, rules rendered in bashy's style); `inet netavark` held the FORWARD accept and the per-network masquerade chain for the subnet; a named network on 10.231.47.0/24 had egress and aardvark-dns resolution, and the default network moved to a free range had egress and DNS through WSL's DNS proxy with no other change.

Fix (bashy `b190d8b7`, `optional/podman`): the containers.conf bashy writes for the pinned engine sets `default_subnet` to the first free 10.87..10.80/16 when an equal or more specific host route on another interface covers 10.88.0.0/16 (read from /proc/net/route, no host tool); the range `podman0` already carries is kept so running containers tear down consistently.

Gate-host proof (podman adapter built from the fix, same bashy binary): default bridge 10.87.0.0/16, curl to a public IP 301, `getent hosts` and curl by name 200 via WSL's DNS proxy; `-p 18471:8080` answered 200 on 127.0.0.1 and on the host address; `network create` + run (egress 301, by-name 200) + `network rm` succeeded. No host iptables/nft on the path.

Side findings, not causes (follow-up): IPv4 payload matches in the inet table lack the nfproto dependency; netavark base rules duplicated; `nft -j list` chain handles 0; `nft -a` refused. Mixed old/new adapters on one host can fail a teardown (seen once during the proof, cleaned up).
