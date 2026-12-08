---
id: 89afb3f32f63
kind: bug
title: examples/desk/kit v0.5.0 exists only in local module caches; the gate host's rebuild hashes differently from go.sum (TestDeskSkillDocumentedVerbsValid red in the official image)
seq: 3843
status: done
priority: p1
created: 2026-12-08T14:39:21.726935Z
closed: 2026-12-08T17:35:39.609061Z
---

Found in the rc.48 gate 2026-12-08: proxy.golang.org has no examples/desk/kit/v0.5.0 (no tag); the image's go fetched a locally rebuilt v0.5.0 with h1:m+U1EUS8..., while go.sum (examples/calendar, desk/page, form, chart) pins h1:7R22HXsU... from the dev box cache. Kit sources are unchanged since 54fcfae9. Venue fix for rc.48: the verified dev-box copy was seeded into the gate host's bashy-build-cache volume. Real fix: publish desk kit (and chart) as real tags or through bashy mod proxy on every gate host, so builds are reproducible.


Fixed 2026-12-08, bashy 4c8c44b9 plus tags examples/desk/kit/v0.5.0 and examples/desk/chart/v0.1.5. Root cause: the versions were never tagged; go.sum took hashes from zips built locally on the dev box, while a zip fetched from the repository also carries the repository-root LICENSE, so clean builds computed m+U1EUS8 (kit) and R2LCCo8P (chart). go.sum now pins the canonical hashes; verified from an empty module cache with GOPROXY=direct. Dev-box module cache refreshed. Remaining venue step before the C3 gate: purge the two stale entries from the gate host build-cache volume (they were seeded there as the rc.48 workaround).
