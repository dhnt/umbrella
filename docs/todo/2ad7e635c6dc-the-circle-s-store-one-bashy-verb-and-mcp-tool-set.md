---
id: 2ad7e635c6dc
kind: enhancement
title: 'The circle''s store: one bashy verb and MCP tool sets, shows and verifies a store of kind github, drive or s3'
seq: 3734
status: done
priority: p0
labels:
    - chat
    - meet
    - storage
created: 2026-12-05T22:12:27.524647Z
assignee: agy-gemini4-carbon
sprint: 795
sprint_id: 5e960a5b-3a65-51be-be6f-12329464a109
sprint_title: Chat and meet between vendor assistants
closed: 2026-12-06T04:13:17.157512Z
closed_by: claude-opus5.5
---

Owner, 2026-12-05: the address of a circle's backing store should be a property of the circle itself.

Today (read at source and on the public wire): the store is one address per circle in meaning, but it is kept on the owner's PROFILE, as a tagged link on the profile card for that circle, set with bashy profile storage set CIRCLE. The reason is that a circle is not a record of its own on the hub: it is a name that members carry (the public members wire says a circle exists while some member carries it), so there is nowhere to hang a property; the per-circle card was the one per-circle place an owner had, and it needed no hub change (Sprint 789).

What that costs: the owner has to think about a profile card instead of the circle; chat is tied to profile visibility (a private profile could not hold a store, which is what made todo 102e70fe take five rounds, and the own-outposts store had to go under a reserved card audience); setting the store is a profile write, which the live hub cannot take from a paired machine until its next release.

Asked, in two steps, neither started:
1. bashy side, no hub change: the owner sets and reads the store on the circle (a circle verb and its MCP tool; errors and help speak of the circle, never of a profile card). Underneath it still writes the card. Existing commands keep working.
2. With a hub release: a circle becomes a record with attributes on the hub, the backing store the first; the store address is then served to exactly the circle's members by the circle; the card link is dropped after a compatibility period. This half is a hub change and is filed in the hosted store when step 1 is planned; public notes refer to the public wire only.

Keep the owner's governing assumption (story b358ef6a): one private GitHub repository per circle, every member has a GitHub account, the owner adds members as collaborators. Design note first; not started.

Owner, 2026-12-05 (evening): the store follows the circle's members. A team that is already on GitHub (a company team, for example) naturally uses a GitHub repository; a personal circle, such as the owner's own machines, uses a Drive folder or S3-compatible storage. All three remain supported choices, picked per circle.

## Triage, 2026-12-05 night (owner's go on the revised plan)

Story 1 of the revised plan. Scope = step 1 only (bashy side, no hub change): a circle verb and its MCP tool; kind is github | drive | s3 (drive and s3 are refused with the cause and the story that builds them until they land); underneath it still writes the card. Step 2 (the circle as a hub record) is filed as a hosted-store follow-up, not this sprint. Acceptance: unit tests on every error (cause + fix); the matrix (6344b942) sets its stores through this verb.

## Owner decision, 2026-12-05 night: two store kinds

Store kinds are two, consistent with each other: git (any Git remote: GitHub, GitLab, self-hosted, a repository on the owner's own outpost) and drive (an rclone remote with a provider preset: Google Drive, OneDrive, Dropbox, the owner's own S3-compatible service, WebDAV). For a user's own service: one repository or one folder PER CIRCLE, no encryption. Only the dhnt default store (dhnt's S3) uses one bucket with a folder per circle and encryption on the machines before upload, always on. The verb takes --kind git|drive|dhnt (github accepted as an alias of git); run steered 2026-12-05 night.
