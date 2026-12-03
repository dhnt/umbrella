---
id: 3d58dd70569a
kind: task
title: 'outpost: the satellite attach MCP call can lose its reply when the daemon restarts to apply the tunnel change (client sees EOF although the attach succeeded); seen once in the cloudbox release e2e multi-attach scenario at v0.18.87 candidate, passed on two reruns. Answer the call before restarting (or return a ''restarting'' result), and let the e2e tolerate a reconnect.'
seq: 3453
status: todo
priority: p2
created: 2026-12-02T14:10:17.270472Z
---
