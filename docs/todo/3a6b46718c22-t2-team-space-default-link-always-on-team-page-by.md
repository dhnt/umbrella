---
id: 3a6b46718c22
kind: feature
title: 'T2 Team space default link: always-on team page by the personal page path, with a redirect to a hosted app'
seq: 3773
status: done
priority: p1
labels:
    - shaping
created: 2026-12-06T17:48:44.135814Z
assignee: claude-opus5.5
sprint: 803
sprint_id: 063b166d-6a9a-5f7e-b17d-82aa99782315
sprint_title: 'Team space: A/O/C for any team style'
closed: 2026-12-08T02:22:37.191684Z
closed_by: claude-opus5.5
---

Plan: docs/sprint-803-master-execution-plan.md. Owner 2026-12-06: a team space starts initialized at niwota.info/teamspace/ as the team counterpart of the personal niwota.info/page/, is the default link and always on, and the owner can point it at a satellite-hosted app. First read how Sprint 782 serves the personal page and confirm teamspace is the same path with a group key, not a new mechanism; record the finding here before any code. Then the recipe initializes the page and prints the link; a redirect or embed setting like profile embed points it at an outpost or satellite app. The hosted route is filed on the hosted side against the public wire contract and ships with the release train. Verification: sandbox e2e with a fake hub serves the team page and follows the redirect.

## Finding before code, 2026-12-07 (Sprint 803 manager, read at source)

- **How the personal page is served today.** It sits at `niwota.info/<profile-id>`, not `/page/<…>`: a single path segment is the owner's profile id (a UUID, not a handle). The profile holds cards and an optional approved variant per audience: `public`, or a circle, picked by the viewer's circle in the owner's membership. With a variant, the hub serves that variant's document, read from the owner's paired machine. Without one, it renders the card. `bashy profile embed URL` sets a plain link on the card, not a redirect and not a frame: the page forbids framing.
- **Groups.** Groups exist as named per-owner groups, and rooms exist per circle. Neither is tied to profile pages. Nothing named "teamspace" exists on the hosted side; on the client it exists only as the T1 recipe and its sentence-list entry.
- **Conclusion: the same mechanism, with one new key kind.** `/teamspace/<owner-profile-id>/<group>` can reuse the same handler, card shape, variant read and embed field. The one change is that the owner's profile holds an entry keyed by group beside the circle- and public-keyed ones. It is shown to a viewer who is in that group in the owner's circle, with the same uniform "missing" answer otherwise. A group-owned entity with its own id would be a new mechanism, and is not proposed.
- **Minimal change.**
  - Hosted, on the public wire: `GET/HEAD /teamspace/<owner-profile-id>/<group>` on the page host. The existing profile read and write API accepts and returns the group-keyed entries. With no card set, a default team card shows the group name, the members the viewer may see, and links to the room and the app.
  - Client (yoke): a `--group NAME` audience beside `--circle` and `--public` on `profile card set|remove|show` and `profile embed`, plus a way to print the team link. The T1 recipe prints that link as the team's address.
  - The "point it at a satellite app" part stays the embed link, as for the personal page.

## Manager brief, 2026-12-07: client side and sandbox proof (one yoke run)

Repository: yoke, current main. Following the finding above; do not invent a new mechanism.
1. A `--group NAME` audience beside `--circle`/`--public` on `bashy profile card set|remove|show` and `profile embed` (yoke `pkg/social/profile_cmd.go`, the shared audience-flag helper). A group-keyed entry is stored in the same profile config the circle and public entries use, and is sent through the same profile API.
2. A way to print the team's address, `niwota.info/teamspace/<owner-profile-id>/<group>`. Prefer a flag on an existing verb (for example `profile show --group G --url`) over a new verb.
3. The fake hub (`pkg/fleet/cloudboxfake`, beside `profile_page.go`) serves `GET /teamspace/<owner-profile-id>/<group>`:
   - a viewer in that group of the owner's circle gets the group's card;
   - with no card set, a default team card naming the group and linking the room and the app;
   - with an embed set, the embed link;
   - anyone else gets the same uniform "missing" answer the personal page gives.
4. A sandbox test drives 1 to 3 end to end through the fake hub: member allowed, outsider refused, embed shown.
Errors name cause and fix. No vendor names. The real hosted route is filed on the hosted side and rides the release train, not this run. Verify: `GOWORK=off go test -count=1 ./pkg/social/ ./pkg/fleet/cloudboxfake/`. Trailers: Sprint #803, Story-ID 3a6b46718c22.
