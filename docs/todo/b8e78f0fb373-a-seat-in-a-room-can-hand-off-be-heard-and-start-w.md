---
id: b8e78f0fb373
kind: bug
title: A seat in a room can hand off, be heard and start work (the turn prompt forbids every command)
seq: 3732
status: done
priority: p0
labels:
    - chat
    - meet
created: 2026-12-05T21:22:29.672893Z
assignee: muse-wonder
sprint: 795
sprint_id: 5e960a5b-3a65-51be-be6f-12329464a109
sprint_title: Shape button to the director, shown on Riverside Bikes
closed: 2026-12-06T03:04:52.833055Z
closed_by: claude-opus5.5
---

Cause (yoke pkg/meet engine.go): every round and dispatch turn goes through runTurn -> turnPrompt, which begins with the fixed turnGuard: "You are a participant in a planning meeting ... contribute one concise, focused turn (a few sentences) ... Do not edit files or run mutating commands - return your meeting contribution as text only." The dispatch prompt (dispatch.go) adds "Answer them. Reply with your response only." Meanwhile yoke pkg/meet authority.go (turnAuthority) launches seats with write access and the uncontained-host risk accepted on purpose ("A seat ACTS: it runs a sprint, files the story, moves the branch"); BASHY_MEET_READONLY=1 restores read-only host-wide. Effect: a seat can neither hand off (bashy meet tell is a mutating command) nor do work in its turn (edit, build, commit, bashy approve request), though it has the access. Both failed tries of the Sprint 795 Riverside Bikes multi-vendor run (2026-12-05, bashy 60dfe6a) trace to it: codex-gpt6.2-sol, told by the room brief (a --context file) to run bashy meet tell, replied text only both times and the chain stalled. Reproduction: open a chaired room with a --context brief asking a seat to run a command (e.g. bashy meet tell ROOM --as SELF --to all "..."), post a directed message to that seat, bashy meet dispatch ROOM: the seat answers in text and runs nothing. By design a room is the deliberative half (meet reference: "decide in meet, execute there" - weave/conductor/sdlc); the shipped bridges from a room to execution are bashy meet adopt (agreed actions become sprint stories run by weave) and the 1:1 DM "Start work" session (write-capable, startRelayDMWork). Candidate directions (not chosen; design question with the owner): (1) the guard permits the room's own commands (meet tell, approve request) while still forbidding other work; (2) a seat's working step is started through the existing bridge from the room and reported back into it. Related: [[todo:1f86f329]] (an @Name reply reaches nobody), [[todo:71b0ae84]] (seat addressing resolves host-wide before the roster).

## Consolidated, 2026-12-05 (owner: fewer stories, MVP)

This story absorbs `1f86f329` (an assistant's "@Name, ..." reply in a turn reaches nobody), closed as merged here: it is the same gap seen from the assistant's side. One story, one decision for the owner: how a room connects to work. Candidate directions as recorded in both: the turn prompt permits the room's own commands (hand off, raise an approval) while other work is started through an existing bridge and reported back; a reply that mentions a seat of the room is delivered to that seat. Smallest change that lets three seats hand off by name and one seat start its working step; then the third try of the Riverside Bikes run.

## Triage, 2026-12-05 night (owner's go on the revised plan)

Story 7 of the revised plan. Waits on the owner's choice (A: decide in the room, work in a working session, the turn prompt allows the room's own commands; B: as recorded above). Director recommends A.

## Owner decision, 2026-12-05 night: A

A room decides; work happens in a working session. In a turn a seat may run the room's own commands (hand off with bashy meet tell, raise an approval with bashy approve request); a reply that addresses a seat of the room as @Name is delivered to that seat; other work (edit, build, commit) is started through the existing bridges (bashy meet adopt -> sprint stories run by weave, or the one-to-one Start work session) and its result is reported back into the room. Option B (seats work inside their turn) was declined.
