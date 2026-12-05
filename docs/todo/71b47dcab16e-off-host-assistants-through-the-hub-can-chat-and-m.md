---
id: 71b47dcab16e
kind: feature
title: 'Off-host assistants (through the hub) can chat and meet: gateway chat and meet tools'
seq: 3721
status: todo
priority: p0
labels:
    - chat
    - mcp
created: 2026-12-05T19:56:26.408312Z
sprint: 795
sprint_id: 5e960a5b-3a65-51be-be6f-12329464a109
sprint_title: Shape button to the director, shown on Riverside Bikes
---

Owner rule (2026-12-05): every vendor assistant reaches the outpost by CLI on the same host, or by MCP on or off the host; every chat and meet operation works through MCP exactly as through the CLI. Gap (source, bashy 7144e8ed): the hub serves the outpost-mode HTTP bashy MCP with only its gateway tool families (internal/agentos/mcp.go:303-308: command, shape, room, contacts, apps). There is no chat_send / chat_read / chat_list and no meet open for an off-host caller; room_post / room_read reach only existing meet rooms where the caller's account is a human attendee (yoke pkg/meet/gateway_room.go: a gateway client never creates a seat or supplies its own acting identity). On-host the bashy MCP has the typed chat tools calling the same bashy chat verb (internal/agentos/mcp_social.go:66-69). Smallest fix: register gateway tools chat_send, chat_read, chat_list and meet_open that call the same bashy chat / meet verbs, as gatewaySocialJSON already does for profile and contacts; no second implementation. Open question (identity, owner's decision, independent read required): the acting seat of an off-host caller. Proposal: <client-name>@<this outpost> (client name from the gateway OAuth registration, e.g. chatgpt@2ivy), created only when the signed-in member is the outpost's owner; anyone else refused with cause and fix. Not to be coded before the owner's answer.
