---
id: a06182ca17d9
kind: task
title: 'rc.42 red 3 (blocks promotion): after upgrading rc.41 -> rc.42 with the documented one-liner, bashy podman/oci (and likely any of the 47 adapters moved custom/ -> optional/ in 0b3e0733) fail: the adapter rebuild needs this release''s source, the upgrade keeps the rc.41 source pin (defaults ''already set up; skipped''), src fetch refuses a checkout at another commit (message only under debug), then falls to a bare go build (''go.mod file not found''). Fix at the cause in bashy: a source checkout bashy created is refreshed to the release commit on upgrade/first use (never refuse silently); surface the refusal; add an upgrade test (install N-1, upgrade to N, run a moved adapter) to release QA. Target rc.43.'
seq: 3435
status: done
priority: p0
created: 2026-12-01T21:42:26.898354Z
assignee: claude-fable5.2
sprint: 771
sprint_id: d8f51a0f-509c-53d3-8aa1-e6be98a8a528
sprint_title: 'Vendor ranking and integration plan: identify, rank and integrate assistants and services (catalog-driven)'
closed: 2026-12-02T01:47:53.280861Z
closed_by: claude-opus5.5
---

## Brief (conductor, 2026-12-01)

Reproduce first as a user does: a clean Ubuntu 24.04 container with curl only, install rc.41 with the
documented one-liner (`--version v1.0.0-rc.41`), run `bashy podman --version`, upgrade to
`v1.0.0-rc.42-dev` with the same one-liner, run it again (fails). Fix at the cause in bashy (src pin
refresh for a checkout bashy created; the refusal surfaced instead of the bare go.mod error); never
delete a user-modified checkout silently. Add a unit test for the refresh decision and an upgrade case
to the release QA lane (N-1 -> N, a moved adapter). Work off current bashy main on branch
`fix-a06182ca-upgrade-src`; the conductor is integrating other branches into main in parallel, so keep
the change narrow. Containers and tests on the gate host (Linux lane), never the dev box.
