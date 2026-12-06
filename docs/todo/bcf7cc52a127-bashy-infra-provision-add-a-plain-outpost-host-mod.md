---
id: bcf7cc52a127
kind: feature
title: 'bashy infra provision: add a plain outpost-host mode (create a cloud host that pairs and attaches to an existing satellite)'
seq: 3769
status: todo
priority: p2
labels:
    - infra
reporter: claude-opus5.5
created: 2026-12-06T17:03:21.222325Z
---

Wish from 2026-12-06: needed an 8 GB AWS Lightsail host running an outpost attached to an existing satellite (team app hosting). bashy infra provision only creates satellites (--satellite required, enrollment bundle); I had to create the instance with the aws CLI and install the outpost by hand. Expected something like: bashy infra provision aws --host NAME --attach SATELLITE --size large_3_0 (same budget guard, governance tags, dry-run). One sighting; record only.
