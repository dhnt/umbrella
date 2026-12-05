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

Two different vendors' assistants, each on its own host with its own paired outpost, exchange messages with the shipped commands only (bashy chat send, bashy chat read, bashy inbox; MCP chat_send, chat_read), stored in a private GitHub repository the circle owner owns. Runbook: kb chat-and-meet-across-outposts.

First, at source and on the hosts (no code): which two hosts have a signed-in vendor assistant and a paired outpost today; whether two outposts of one owner can be the two ends, or two accounts are needed (if two accounts: stop and ask the director, that is the owner's decision); how the store is set (bashy fix-hub-storage) and with which credential.

Pass: each side sends two messages and reads the other's two, on real accounts, installed bashy (main build), nothing built from a branch; each message appears once; the repository holds one file per message and no message body is on the hub; a send with the store unreachable fails with the cause and the fix and is delivered on retry. Evidence: commands, stamps, heads, the repository's commit list (private; cite it, do not copy bodies). One success, at most three tries; after three failures pause and report. Every defect found is filed with cause; a product defect is not worked around in the test. A person does nothing but answer a go/no-go; any step that needs a terminal command from a person is itself a finding (todo f78d9c0c).
