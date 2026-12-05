---
id: a6a63589af78
kind: bug
title: A circle member needs their own GitHub account to chat with the circle owner
seq: 3723
status: todo
priority: p0
labels:
    - chat
created: 2026-12-05T20:30:10.413122Z
sprint: 795
sprint_id: 5e960a5b-3a65-51be-be6f-12329464a109
sprint_title: Shape button to the director, shown on Riverside Bikes
---

Found 2026-12-05 (owner's question before the case 2 invite). Only the circle owner has a store (one private repo linked on the circle card), but each member's outpost reads and writes it with the real git binary and the host's own Git credential helper (yoke pkg/feed/sink_git.go, pkg/feed/gitstore/git.go; GIT_TERMINAL_PROMPT=0), and the store's share list is GitHub logins (pkg/social/circle_storage_github.go readers; profile storage verify --reader). So every member must create a GitHub account, accept the collaborator invitation, install git and sign in to git's credential manager (or supply GH_TOKEN via bashy ask --channel rendezvous). No shipped command issues an owner-side credential, relays writes through the hub, or serves a member without a GitHub account. A product problem for chat between owners. Fix to design (credential change, independent read required): e.g. the owner's agent issues a per-member-outpost write-enabled deploy key through the GitHub API it already uses for the share list, delivered over the existing invite/accept path and revoked when the membership ends; members then need no GitHub account.

Proposal (needs the owner's decision and an independent read; not coded): a per-member-outpost write key issued by the owner's agent, delivered over the invite and accept path, revoked when the membership ends.

Git on the member's host: the store already runs bashy's provisioned git (yoke pkg/feed/gitstore/git.go `Bin = gitscm.Path`: MinGit on Windows, never on PATH; the missing-git error names `bashy git-scm --version`), so git is not a separate install on Windows; on other systems the platform git is used.
