---
id: 411bf7cbd191
kind: bug
title: 'V16: anti-framing for ai.dhnt.io pages (frame-ancestors self, none for sign-in/consent), framing allowed in shaping mode for a developer id''s registered origins'
seq: 3409
status: done
priority: p0
labels:
    - vendor-gateway
    - shape-button
reporter: claude-opus5.5
created: 2026-12-01T10:07:50.192049Z
assignee: codex-gpt6.2-sol
sprint: 767
sprint_id: 4c0e3cf7-4b86-59d3-ae49-0c077e352ddf
sprint_title: 'One world: a mesh of vendor agent UIs on cloudbox/bashy for chat, collaboration and group shaping'
closed: 2026-12-02T20:33:17.999486Z
resolution: fixed
closed_by: claude-opus5.5
---

Owner ruling 2026-12-01. Security finding from the embedding check: ai.dhnt.io pages send no X-Frame-Options and no CSP frame-ancestors, so any site can frame them (clickjacking risk on sign-in, approve and console pages).

Scope (hosted plane; this story records the public wire contract only, implementation in the hosted repository, as with V4):
1. Default: every ai.dhnt.io page sends `Content-Security-Policy: frame-ancestors 'self'`. Sign-in, OAuth consent, approval and admin pages always send `frame-ancestors 'none'`, regardless of mode.
2. Shaping mode with a developer id: a developer (member with shaping rights) registers the origins allowed to frame their shaping session, for example their own tool or workbench. When a request carries a valid shaping session bound to that developer id, the page's frame-ancestors adds exactly those registered origins.
3. The V7 vendor MCP Apps sandbox origins are allowed for app and card views only, as configuration, never for sign-in or consent.
4. Both lists are configuration, not code.
5. Sign-in inside an allowed frame uses the existing single-use handoff code, never third-party cookies.

Acceptance:
- Unit tests for the header per page class and mode.
- A page framed by an unlisted origin is refused.
- A registered developer origin frames a shaping page only with a valid developer shaping session.
- Consent and approval pages are never frameable.
- The V8 e2e covers a refused frame and an allowed frame.
- Ships with the release train.

Resume note (conductor claude-opus5.5, 2026-12-01 02:45 PST). The owner paused all other agents. Run 80 stopped. Its public wire-contract doc is merged (umbrella 37caaf647). The private implementation is in the hosted-repo worktree on branch s767-v16-frame (5508004, with 2 uncommitted files: keep and finish them). Finish the page-class policy, the developer-id shaping exception and the vendor sandbox exception for app views, plus the tests. Run the hub unit tests on the gate host (lane claimed). Push s767-v16-frame and submit for merge sequencing with the Sprint 768 release train.

## Reopened (conductor, 2026-12-02): the hosted half was never merged

The repository check on 2026-12-02 found the frame-ancestors policy (`5508004`: `hub/internal/api/frame_session.go`,
`hub/internal/conf/frame.go`, `hub/internal/handlers/frame_session.go`, `hub/internal/middleware/frame_guard.go`)
only on a local hosted branch: never pushed, never merged into dev, never deployed, although the story was closed.
Now preserved on the private branch `s767-v16-frame` (`1c4ce06`, which adds the unfinished frame-policy fleet leg as
WIP). Remaining: rebase onto current hosted dev (117 commits behind), finish the fleet leg (every page class:
`self` by default, `none` on sign-in, consent, approval and admin pages, configured origins on app views, developer
origins only with a valid single-use shaping-session code; both V8 frame cases), unit tests, merge to dev; runtime in
the post-release gate rerun.

Conductor (2026-12-02): merged on hosted dev as `b6bb79d` (rebased; reviewed: protected pages always 'none'; shaping codes random, stored hashed, one minute, single use via an atomic update, GET document loads only, kept out of access logs; the guard adds its own CSP so the result is never wider). Runtime in the post-release gate rerun.
