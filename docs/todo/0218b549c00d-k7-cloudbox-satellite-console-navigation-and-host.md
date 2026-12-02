---
id: 0218b549c00d
kind: task
title: 'K7: cloudbox/satellite console navigation and host status fixes (owner 2026-12-01)'
seq: 3443
status: done
priority: p0
created: 2026-12-02T07:49:35.933347Z
sprint: 770
sprint_id: 197a5dd2-41c4-5e21-a619-fb8dc8667075
sprint_title: 'Easy onboarding P0: free first agent and one kb everywhere (ai.dhnt.io/kb = bashy kb = GitHub = local)'
closed: 2026-12-02T08:08:34.616033Z
closed_by: claude-opus5.5
assignee: claude-fable5.2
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

## Delivery record (2026-12-02)

Hosted branch `s770-k7-console-nav`, one commit `3aa9782` on hosted `dev` at `17eff3f`; not pushed, not
merged. The embedded UI bundle is not rebuilt in the commit: that happens at the next release.

What was found for a satellite-attached host on the master (scope item 2, conductor's question):

- Gateway `hosts`: the host was listed with every worker `offline`. The master's only evidence is its own
  tunnel, which such a host never opens.
- Gateway `next_steps`: the outpost row was `offline` ("N paired, none online"), the next step was
  "start outpost", and shaping was `blocked` on "needs a paired computer online". This is the loop the
  assistant ran.

Public wire contract after the change (master only; a satellite reports its own live status as before):

- `hosts`: an entry for a host that is attached to a satellite, with no live evidence on this server,
  carries `"status": "paired"` and `"hint": "Paired. Live status is on your satellite's page: <URL>. This
  server does not see it, so there is nothing to fix here."`; its workers read `unknown`, not `offline`.
  Both fields are absent on every other entry. The tool description says what `paired` means.
- `next_steps`: the outpost row is `ok` with the detail "N paired, M through a satellite." plus the same
  hint; it is never the next step, and shaping is not blocked by it. A host with no satellite and no live
  evidence is still `offline`, with the same "start outpost" step as before.
- The two `how` lines that name the console page say "Outposts" (was "Hosts"). The kb pages generated
  from bashy `kb/defaults` still say "Hosts"; they change in bashy, not here.

Decisions made while implementing, for the reviewer:

- On the master the console item in the menu reads "Console": with "Home" renamed to "cloudbox", the
  console item (named "Cloudbox" there) would differ from it by one capital letter. On a satellite it
  keeps the satellite's name.
- The menu item "Your hosts (N)" reads "Your outposts (N)", to match the renamed page.
- The master shows "Paired" for every host row, including a host that tunnels to the master directly
  (owner: online status only on satellite pages). A standalone server keeps the dot.
- The pairing instructions are on the Outposts page of the master and of a standalone server. A
  satellite's signed-out landing page is a sign-in only, so its Outposts page has none.
- The Periscope launcher's optional Overview on the master still counts "hosts online" from the same
  evidence. Not changed (outside the host list this story names); worth a follow-up.
- The link to the satellite comes from the satellite's own host report, else from the owner's assignment
  list, so a host attached minutes ago to someone else's satellite shows "Paired" without the line until
  that satellite's next report.

Evidence, fresh run on the gate host (Ubuntu-24.04 lane, root) at `3aa9782`, with `17eff3f` beside it:

- UI in the node:22 container (node 22.23.5, pnpm 10.15.1): `pnpm test` 107 of 108 pass; `tsc -b` exit 0;
  `pnpm build` exit 0. The one red, "PeriscopeLayout signed-out satellite vs master > preserves master
  landing chrome and marketing content", is red on `17eff3f` too (test defect, todo `f69ffa68`). `17eff3f`
  has a second red, the header test for the removed menu slot, which this story replaces.
  New tests by file: profile dropdown (items on master and satellite), sidebar data (navigation by role),
  sidebar logo (link on master and satellite), host status (row on master and on a satellite), Outposts
  page (title, pairing section equal to the landing's, master and satellite rows), plus the menu model
  and header tests updated.
- Hub (Go 1.27.4): `go vet` on handlers, api, server exit 0; `go test -short -count=1` on handlers `ok`,
  including the new `TestNextStepsLadderPairedThroughSatellite` and
  `TestMCPMasterReportsSatelliteHostAsPaired` and the existing next_steps and gateway tests (34 pass by
  name under `NextSteps|MCP|Gateway`). The satellite build mode compiles; its handler test package does
  not, on `17eff3f` and on the candidate alike (todo `f69ffa68`), so no handler tests ran in that mode.
- First attempt, venue causes, both fixed in the run and neither in product code: three landing tests
  failed on candidate and base alike because only `ui/` was mounted in the container (they read files
  under `hub/`); three feed cross-check tests failed because the host's node is 18 (they need 20 or later).
- Not run: the multi-satellite e2e. Its browser check for the menu button is updated to the new
  placement, and that edit is unverified until the scenario runs with a browser in the sandbox image.
