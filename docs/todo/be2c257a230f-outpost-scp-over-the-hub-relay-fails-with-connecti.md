---
id: be2c257a230f
kind: bug
title: outpost scp over the hub relay fails with 'connection lost' past the relay's ~10 MB transfer limit, naming no cause or fix
seq: 3733
status: todo
priority: p2
labels:
    - outpost
created: 2026-12-05T21:39:23.415541Z
---

Seen 2026-12-05: copying a 294 MB file to a paired host over the cloudbox relay (outpost scp, hub route; lan-direct and mesh-direct not available) failed after ~5 minutes with 'copy ./bashy-new.exe -> C:/...: connection lost'. Per the owner the relay limits transfers to about 10 MB. The error names neither the cause (relay size limit) nor the fix (use a direct path: outpost peers route-to / mesh-direct, or build on the target). Fix: outpost scp checks the size against the relay limit before sending on the relay route and refuses with cause and fix; a mid-transfer cut on the relay says so.
