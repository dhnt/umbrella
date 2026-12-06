---
id: a6a63589af78
kind: bug
title: A circle member needs their own GitHub account to chat with the circle owner
seq: 3723
status: wontfix
priority: p0
labels:
    - chat
created: 2026-12-05T20:30:10.413122Z
sprint: 797
sprint_id: 455dfa19-e0e1-5945-8e7b-2457d28f106d
sprint_title: Shape button, decision page and Riverside Bikes live tests (moved out of Sprint 795)
closed: 2026-12-06T01:58:43.908487Z
---

Found 2026-12-05 (owner's question before the case 2 invite). Only the circle owner has a store (one private repo linked on the circle card), but each member's outpost reads and writes it with the real git binary and the host's own Git credential helper (yoke pkg/feed/sink_git.go, pkg/feed/gitstore/git.go; GIT_TERMINAL_PROMPT=0), and the store's share list is GitHub logins (pkg/social/circle_storage_github.go readers; profile storage verify --reader). So every member must create a GitHub account, accept the collaborator invitation, install git and sign in to git's credential manager (or supply GH_TOKEN via bashy ask --channel rendezvous). No shipped command issues an owner-side credential, relays writes through the hub, or serves a member without a GitHub account. A product problem for chat between owners. Fix to design (credential change, independent read required): e.g. the owner's agent issues a per-member-outpost write-enabled deploy key through the GitHub API it already uses for the share list, delivered over the existing invite/accept path and revoked when the membership ends; members then need no GitHub account.

Proposal (needs the owner's decision and an independent read; not coded): a per-member-outpost write key issued by the owner's agent, delivered over the invite and accept path, revoked when the membership ends.

Git on the member's host: the store already runs bashy's provisioned git (yoke pkg/feed/gitstore/git.go `Bin = gitscm.Path`: MinGit on Windows, never on PATH; the missing-git error names `bashy git-scm --version`), so git is not a separate install on Windows; on other systems the platform git is used.

## Design approved in principle (director for the owner, 2026-12-05); conditions

Design: the member's outpost generates one SSH key pair per owner store it belongs to and keeps the private half; only the public key is published, tagged for that owner and circle, in the member's own card Links for that circle (like the existing `#bashy-circle-storage=` tag); the owner's agent, on its contacts sync, registers it on the store repository as a write-enabled deploy key and removes it when the membership ends. A member does one thing: accept the invite. No secret travels through the hub or the invite.

Conditions:
1. Before any code, one real, reversible write proves the hub accepts a tagged public key in card Links and that the other side reads it back. Needs the profile:write grant (its request failed earlier; todo 0f5515a6). If the hub refuses a non-URL link: stop, that is a hub change for the owner.
2. Pin github.com's published host keys in the ssh command; never accept-new, never off.
3. First version uses the system ssh (Windows 10+ OpenSSH, macOS, Linux); a member host without one fails with the cause and the fix. The pure-Go ssh shim is a follow-up. Checked: the second owner's laptop has C:\Windows\System32\OpenSSH\ssh.exe (OpenSSH_for_Windows 9.5p2).
4. Keys follow membership: added only for an active mutual member of that circle whose own card carries the key tagged for that owner and circle; removed on the owner's next sync after the membership ends or the store moves; the owner's side keeps the list of key ids it created and removes only those. A key on the card of someone who is not an active member of that circle is ignored (test).
5. The member's first send before access is granted fails with the cause and the fix and is delivered on retry.
6. The owner's token scope (repository administration: a classic PAT with repo, or fine-grained Administration: write) is stated in the store setup error and the runbook up front.
Order: a worker starts only after 102e70fe round 4 is with its reader; a different vendor from that reader; its own independent read before landing.

## Owner, 2026-12-05 (later): parked

The owner set the order of stores: a GitHub store requires every member to have a GitHub account; a Drive store requires a Google account; S3-compatible storage (story S1) serves members with neither. So this per-outpost repository key is not needed for the GitHub store. Parked, not coded; the design note and its six conditions stay here in case it is wanted later.

## Triage, 2026-12-05 night (owner's go on the revised plan)

Closed (owner parked it 2026-12-05): a GitHub store requires every member to have a GitHub account; members with neither GitHub nor Google are served by the S3 store (6457c353). The design note above stays for reference.
