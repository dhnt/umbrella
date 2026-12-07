---
id: e34b5d4f8d77
kind: bug
title: a member with no card for a circle is invisible to that circle
seq: 3780
status: todo
priority: p1
labels:
    - chat
created: 2026-12-06T21:14:39.394945Z
---

Found in Sprint 795 T1. A members-visible profile with no card for the viewer's circle answers not found on lookup by email, so contacts sync skips it and chat cannot reach the person. Either fall back to a minimal card (display name) or make the lookup error say which card is missing and how to add it (bashy profile card set --circle C display_name=NAME).
