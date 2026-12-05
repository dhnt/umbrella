---
id: ebb8df023c07
kind: bug
title: No shipped command removes a stale host entry from an owner's account
seq: 3718
status: todo
priority: p2
labels:
    - outpost
    - hub
    - agents
created: 2026-12-05T18:50:47.670766Z
---

Found 2026-12-05 while preparing a live chat test: an owner's account listed the same laptop twice after a rename (one entry online, one offline leftover). The owner asked for the leftover to be removed. There is no outpost or bashy verb for it: outpost unpair removes THIS host only, outpost satellite detach detaches this host, and nothing removes another, offline host's entry from the account. The only known way is the kb gotcha recipe (raw calls to the hub as that owner), which is not an agent path: workspace rules say the hub is used through bashy verbs, and every web action has a command.

Asked: one verb (and its MCP tool) by which an owner, or an agent acting for the owner, removes an offline host entry of their own account by name, with a preview of exactly what is removed, a refusal for an online host or another owner's host with cause and fix, and a confirmation that goes through the approval chain because it deletes. Check at source first whether the hub's public wire already offers the call and only the client verb is missing.
