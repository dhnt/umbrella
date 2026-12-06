---
id: 68e2668a0c05
kind: spike
title: 'Creator production hub on a paired laptop: per-production record (assets, AI-use ledger, deal, release, tracking) over trove; phone upload, Instagram/YouTube metrics, TikTok access check'
seq: 3737
status: todo
priority: p3
labels:
    - creator
    - trove
    - research
created: 2026-12-06T03:01:27.218245Z
---

Owner framing 2026-12-05: influencers with a laptop/desktop paired with cloudbox manage and track productions with AI tools; bashy integrates their services across outpost disk, online services and phone. Research and six unfiled gaps: docs/research-creator-production-hub.md. Research only; needs owner approval and a sprint before any build. Related: db0e4553 (creator-shop starter), docs/usecase-solo-creator-release.md, Sprint 639/691 trove.

Owner direction 2026-12-05: trove holds generic folders mounted like Unix mount points (a Drive folder, an outpost local path, ...), not ad hoc entries; a production is an ordinary folder with a production.json. That is already trove's model (longest-prefix mount table). Mount gaps: write to dir:PATH@host (refused as read-only today), replace/version on drive:, one rclone: kind (S3/OneDrive/Dropbox/WebDAV) reusing the Sprint 795 rclone backend (9e31b467), not a second integration.
