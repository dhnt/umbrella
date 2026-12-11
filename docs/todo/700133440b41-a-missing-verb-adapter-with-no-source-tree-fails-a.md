---
id: 700133440b41
kind: bug
title: 'A missing verb adapter with no source tree fails as ''go: go.mod file not found'' with no cause or fix (bashy schedule list in today install; likely the same failure as shape wish --agent, 1193462a)'
seq: 4074
status: done
priority: p1
labels:
    - errors
    - adapters
created: 2026-12-11T07:48:35.622857Z
assignee: claude-fable5.2-s837
sprint: 837
sprint_id: f5467ac6-d791-57fd-bfcf-f2cd3bff78f5
sprint_title: 'Every shipped starter works as designed and advertised: start, create, shape, share, today (six starters, one evidence record)'
closed: 2026-12-11T11:09:50.09087Z
closed_by: claude-fable5.2-s837
---

Found by the Sprint 837 six-starter run on the gate host, 2026-12-10 (row starter=today step=start FAIL): 'today: cannot list scheduled jobs: exit status 1: go: go.mod file not found in current directory or any parent directory; see go help modules. Run bashy schedule list --json, repair the scheduler, then retry bashy today install'. In that fresh home the adapters the harness pre-built (jq, fetch, sha256sum, delegate) work; the schedule adapter was not pre-built, so bashy tried to build it with go and had no module to build from. This is the same message as todo 1193462a (shape wish --agent, 2026-11-23, 'delegate: exit status 1: go: go.mod file not found'), where no code in yoke runs go for the delegate: the likely common root cause is bashy building a verb adapter on first use from a place with no source. To confirm at source: the adapter resolution and build path in bashy (how a verb adapter is located, cached and built; what it does when the source is absent). Expected (owner rule: every error says how to fix it): the failure names the adapter, why it could not be provided (not in the cache, no source to build from, offline) and the command that fixes it. The advice printed today (repair the scheduler) does not match the cause. Related: 1193462a.
