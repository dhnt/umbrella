---
id: 32f8064df067
kind: feature
title: 'T2: Command-running tools are owner-only on every door that carries a caller''s identity'
seq: 3572
status: done
priority: p0
created: 2026-12-04T15:05:06.22098Z
assignee: claude-opus5.5
sprint: 801
sprint_id: 8ab842f0-f529-5477-8a09-399f1f8329d6
sprint_title: 'Vendor assistants as the primary interface: Muse and Google setup, and owner-only command tools'
closed: 2026-12-08T00:48:53.011634Z
closed_by: claude-opus5.5
---

Relation from the stamp, mode against the call's declared effect, arguments against the tool's declaration; refuse by default with one next step. Acceptance: table test over owner, group, world against read, change, act; undeclared or mistyped argument refused. Depends on T1. See docs/sprint-788-master-execution-plan.md and docs/design-agent-identity-chain-taas.md.

## Rescope, 2026-12-06 (after the survey)

Reduced to the one gap the survey found that a member can meet today: on the outpost-fronted server the chat, room, contacts and shape tools check the caller, and the tools that run a command or a script do not. Scope: one function, shared by every door that carries a caller's identity (outpost-fronted server, hosted mode), that takes the caller's relation from what the door already verified and refuses a non-owner any tool that runs arbitrary commands; such a tool cannot be widened by a share (ruling 6). Relation comes from the existing grants; nothing new is issued. No mode per tool, no hook in the shell's command path, no switch.

Acceptance: table test of owner, member and non-member against a command-running tool, a typed tool and a read tool on each door; existing shares and the owner's own calls behave as before. Waits on nothing (T1 is closed).

## Review in the context of Sprint 808, 2026-12-07

Owner 2026-12-07: review this sprint's stories against the community requirements (docs/design-dhnt-agent-community-requirements.md) and Sprint 808.

Serves requirement 5 (rules the system enforces without anyone policing them). Not duplicated in Sprint 808. No scope change. One addition to the refusal text only: the 'one next step' a refused member is given should be a sentence from the official dhnt list where one fits (asking the owner is sentence P1, bashy approve request --kind decision ...), so an agent that learned the list recognises it.

## Built on 2026-12-07

One gate, on both doors that carry a caller's identity (the outpost-fronted server and hosted mode): bashy `9542e0a7`, merged to main (a codex worker; the gate, its call sites and its table test read by the manager). A tool is refused to a non-owner unless it is one of the bounded handlers named in the gate; an unclassified or newly registered tool is treated as command-running; a registered command cannot take a bounded tool's name. The relation comes from the signed stamp the door already verifies. Table test: owner, member, non-member, unstamped and another principal, against a script tool, a typed tool, a read tool, an unclassified tool and `run_tool`, on each door.

**Before the next release train, check this.** On the hosted door the signed v1 identity names the caller but not their relationship, so a hosted call with no relationship stamp is now refused for command-running tools, the owner's own included. An existing test needed that stamp added to keep passing. If today's hosted calls do not carry it, the owner loses command tools through the hosted door until the hosted side sends it. That is the safe failure, and it must be confirmed against real hosted traffic on the gate host before this ships. Not verified here: nothing in this workspace can observe hosted traffic.
