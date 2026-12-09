---
id: ca1226528b69
kind: bug
title: 'meet tell on a board refuses a Claude Code session: no --as (required), --as NAME (cannot author as), --as own instance (session claim requires Card.SessionClaim)'
seq: 3869
status: todo
priority: p1
labels:
    - meet
    - identity
    - agents-are-the-customer
created: 2026-12-09T05:27:00.426382Z
---

2026-12-08 on the dev box, owner asked Claude Code to join a dhnt room with dots and Duet. bashy meet open --board created room 55; then bashy meet tell ROOM 'text' -> '--as NAME is required on a board'; --as claude-code -> 'instance b786e9de-... cannot author as claude-code'; --as claude-b786e9de -> 'take instance ...: room: a session claim requires Card.SessionClaim'. None of the errors names a command that seats the caller. Expected: the opener of a board can post as itself (or the error gives the one command that seats it).
