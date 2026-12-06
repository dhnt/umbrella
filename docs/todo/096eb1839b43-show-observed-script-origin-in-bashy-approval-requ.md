---
id: 096eb1839b43
kind: enhancement
title: Show observed script origin in bashy approval requests
seq: 3755
status: todo
created: 2026-12-06T07:33:17.039279Z
sprint: 800
sprint_id: c4fad6e0-9ee0-502f-9669-1b7873a24a60
sprint_title: OpenWorker adoption trials for bashy
---

Bashy already binds confirmation to session, arguments and effects (bashy/docs/plan-confirm-approval-bridge.md). OpenWorker records the destination reported by a successful download and can surface that history when a later command runs the script. Reference implementation: https://github.com/andrewyng/openworker/blob/83dc779b6e6f36316b4886a7ba460b687d5ae183/coworker/provenance.py

Pilot one file-producing tool and one direct script invocation. Display the observed session action in bashy approve. Describe it as history since the bytes may have changed. Verify the annotation across yield and resume, its absence for failed downloads or another session, and existing single-use approval semantics.
