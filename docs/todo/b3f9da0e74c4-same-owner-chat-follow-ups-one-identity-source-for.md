---
id: b3f9da0e74c4
kind: bug
title: 'Same-owner chat follow-ups: one identity source for host/account; leading-@ seat addresses'
seq: 3719
status: todo
priority: p2
labels:
    - chat
created: 2026-12-05T19:22:05.129446Z
sprint: 795
sprint_id: 5e960a5b-3a65-51be-be6f-12329464a109
sprint_title: Shape button to the director, shown on Riverside Bikes
---

From the independent read of 102e70fe (2026-12-05), deferred: F6 host self-name comes from principal PairedName (agent.json cloudbox.host or legacy agent_name, without a token), the owned-peer list from fleet.PairedMaster (requires a paired token), and profile ownership from social.CircleStorageProfile via ResolveSocialAccount (falls back to env/saved tokens when unpaired); these can disagree on a legacy or half-paired host. F8: a leading @ (@seat@host) skips IsRemoteAddress/LocalSeatAddress in the chat command and meet roster while ResolveRecipient strips it; a transient profile read error at intake reports sender-not-seated instead of the read failure.

## From the final independent read of 102e70fe (2026-12-05; landed as yoke 3f7a9fdf), not fixed

FIX-SOON:
1. relaySharedStorage (yoke pkg/meet/shared_storage.go, shared.go) posts meet messages for an already-open `--circle owner` or outpost-chat mirror straight to the cached st.Storage without re-reading the profile, whereas SendOutpostChat re-verifies the owner store on every send. Reproduction: open an owner-store room, change or remove the owner card link, post with `bashy meet post` in the open room: it still pushes to the old store (receiving outposts hold it as not the owner store).
2. `bashy chat read` (pkg/weave/contact_chat_cmd.go) discards DeliverRemoteMail's report, so held owner-store notices (intake Held) never reach the reader; and on a fresh outpost with no local owner mirror yet, an unreadable profile leaves the held list empty (TestSharedStorageIntakeOutageWithoutMirror). Reproduction: profile endpoint failing, run `bashy chat read`: no held notice is shown.
3. OwnCircleStorage (pkg/social/circle_storage.go) exempts a store from the private-profile refusal when IsOwnerStore(p, address) without requiring circle == owner, and `profile card set --circle owner links=...` bypasses the storage-set checks. Reproduction: on a private profile put the same repository URL on the `owner` card and on `team` by card set: `team` then passes the private refusal (owner admission is still blocked by the one-repository-per-circle check).
NOTE:
4. validStorageCircle now accepts `owner`, so CircleStorageAddresses polls a contact's card tagged `#bashy-circle-storage=owner` (treated as an ordinary member store; ownsStorage false), while CircleStorage("peer/owner") and contact chat refuse it.
5. Owner-store refusal hints via VerifyStorageFix suggest `profile storage verify --address URL`, which skips the owner-only collaborator check that `profile storage verify owner` runs; and the unattributed-caller hint (pkg/bus/board.go BoardIdentity) names `--as`, which `chat send` does not accept.
