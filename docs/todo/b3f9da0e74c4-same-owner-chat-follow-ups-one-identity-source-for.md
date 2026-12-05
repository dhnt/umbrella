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
