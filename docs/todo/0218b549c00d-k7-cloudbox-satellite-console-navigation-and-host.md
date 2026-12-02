---
id: 0218b549c00d
kind: task
title: 'K7: cloudbox/satellite console navigation and host status fixes (owner 2026-12-01)'
seq: 3443
status: todo
priority: p0
created: 2026-12-02T07:49:35.933347Z
sprint: 770
sprint_id: 197a5dd2-41c4-5e21-a619-fb8dc8667075
sprint_title: 'Easy onboarding P0: free first agent and one kb everywhere (ai.dhnt.io/kb = bashy kb = GitHub = local)'
---

## Scope (owner 2026-12-01; conductor decisions in brackets)

Hosted repo (private cloudbox, `ui/` and `hub/`), work on a fresh worktree off `origin/dev`.

1. Navigation.
   a. Remove the separate home menu button from the header (normal mode). Move its items into the profile
      dropdown (top right), and rename the "Home" item to "cloudbox", linking to the master landing page
      (`/` on the master, the master's public URL on a satellite). [Shape-only mode keeps its one menu
      button in the strip: the profile menu is not shown there and it is the only way out.]
   b. The top-left logo (master and satellite) links to the current site's landing page (`/`).
2. Paired hosts on the master. The master's host list shows an online dot from `isHostOnline` (tunnel seen
   on THIS server in 2 minutes); a host paired through its satellite never reaches the master's tunnel, so
   it always looks offline, and an assistant (ChatGPT) looped restarting outpost to make it "online".
   On the master: show "Paired" (no online/offline dot or status button) plus one line: "Live status is on
   your satellite's page" with a link when the host has a satellite. Show the online status only on
   satellite pages. [Also check what the gateway `hosts` tool and `next_steps` say about such a host on the
   master; if they report offline, report "paired" with the same hint, so an agent does not try to fix a
   state it cannot change. Record what you found.]
3. Rename the "Hosts" navigation link and page title to "Outposts" [label and title only; keep the URL
   /cloudbox/hosts]. At the bottom of that page add the pairing instructions for a person and for their
   agent, the same content as the signed-out landing page (reuse its component; one source), so a
   signed-in user does not have to sign out to find them.
4. Remove "Clusters" from the satellite navigation [the page is an inventory gathered on the master, where
   every host is visible; keep it on the master].

Tests: unit tests for each change (nav items by role, logo link, host row on master vs satellite, pairing
section on the Outposts page); `pnpm test`, `tsc -b`, `pnpm build`, and `go test` for any hub change, on
the gate host in the node:22 container (podman needs /usr/sbin on PATH). No release in this story: the
conductor reviews, merges to dev, and ships it with the next cloudbox release.
