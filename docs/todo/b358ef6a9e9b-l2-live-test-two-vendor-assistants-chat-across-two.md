---
id: b358ef6a9e9b
kind: test
title: 'L2: live test, two vendor assistants chat across two hosts over the private Git store'
seq: 3707
status: todo
priority: p0
labels:
    - live
    - chat
created: 2026-12-05T18:04:44.105387Z
sprint: 795
sprint_id: 5e960a5b-3a65-51be-be6f-12329464a109
sprint_title: Shape button to the director, shown on Riverside Bikes
---

Owner, 2026-12-05: a real live test that does not depend on Sprint 794 or Riverside Bikes, run early to expose unrelated issues.

Two different vendors' assistants, each on its own host with its own paired outpost, exchange messages with the shipped commands only (bashy chat send, bashy chat read, bashy inbox; the bashy MCP server's typed tools chat_send, chat_read, chat_list from bashy internal/agentos/mcp_social.go, not the outpost MCP server's chat_send of the same name, which is the mesh direct-message path), stored in a private GitHub repository the circle owner owns. Runbook: kb chat-and-meet-across-outposts.

First, at source and on the hosts (no code): which two hosts have a signed-in vendor assistant and a paired outpost today; whether two outposts of one owner can be the two ends, or two accounts are needed (if two accounts: stop and ask the director, that is the owner's decision); how the store is set (bashy fix-hub-storage) and with which credential.

Pass: each side sends two messages and reads the other's two, on real accounts, installed bashy (main build), nothing built from a branch; each message appears once; the repository holds one file per message and no message body is on the hub; a send with the store unreachable fails with the cause and the fix and is delivered on retry. Evidence: commands, stamps, heads, the repository's commit list (private; cite it, do not copy bodies). One success, at most three tries; after three failures pause and report. Every defect found is filed with cause; a product defect is not worked around in the test. A person does nothing but answer a go/no-go; any step that needs a terminal command from a person is itself a finding (todo f78d9c0c).

## First step: inventory (2026-12-05, read-only)

- Paired outposts of this account (one profile): the dev box (macOS), the
  gate host and the build host (Windows), one remote satellite. The Windows
  host paired to a test hub was left alone.
- Signed-in vendor assistants: only on the dev box (Claude Code, Codex,
  agy). None on the gate or build host.
- A contact chat is between two profiles: yoke pkg/meet/contact_chat.go
  `address()` refuses a peer equal to the sender's own profile
  (recipient-not-in-circle), and the room roster must hold two different
  profile IDs. Outposts of one owner share one profile, so they cannot
  `chat send` to each other. L2 therefore needs a second account with its
  own paired outpost, and a signed-in assistant on a second host: the
  owner's decision, asked through the director. Product question filed
  separately.
- Store: set per circle on the owner's card (`bashy profile storage set`,
  or `bashy fix-hub-storage CIRCLE`), checked with `bashy profile storage
  verify`; the credential is the owner's GitHub credential on the outpost.
  This account has no contacts and no circle storage set yet.
