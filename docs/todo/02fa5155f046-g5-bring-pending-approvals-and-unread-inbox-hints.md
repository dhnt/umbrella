---
id: 02fa5155f046
kind: feature
title: 'G5: Bring pending approvals and unread inbox hints to an open agy session (--hooks and Remote Control)'
seq: 3566
status: wontfix
priority: p3
reporter: agy
created: 2026-12-04T14:45:18.305945Z
sprint: 787
sprint_id: dd73f5d9-4779-5a23-b8e7-0b8f100871d0
sprint_title: 'Google native pilot: bashy gateway behind Antigravity and Gemini'
closed: 2026-12-06T08:38:15.445743Z
---

Backlog (optional P3, mirrors Sprint 785 R5 and Sprint 786 M5); depends on G3. FINDINGS (verified 2026-12-04 against antigravity.google/docs/hooks and internal/agentos/nudge.go): (1) installagent.go currently wires --hooks only for claude and codex; agy lacks partHooks in agentAllSpecs. (2) Antigravity App and agy CLI natively load ~/.gemini/config/hooks.json (global) and <workspace>/.agents/hooks.json (workspace) with SessionStart and PreInvocation events (executed via sh -c on Unix, cmd /c on Windows; CLI ignores hooks inside settings.json). (3) Wire difference: bashy inbox-hook currently outputs hookSpecificOutput.additionalContext, whereas Antigravity SessionStart/PreInvocation expects {"injectSteps":[{"systemMessage":{"systemMessage":"..."}}]} (or {} when empty) and sends camelCase stdin fields (conversationId, workspacePaths, hookEventName). (4) For mobile-to-workstation control (785 R5 second half), Antigravity natively ships Remote Control (agy remote-control start / /remote-control / App toggle -> antigravity.google.com PWA with mobile push notifications), keeping the session on the user's paired machine. SCOPE: teach bashy inbox-hook to emit the injectSteps envelope when invoked for Antigravity SessionStart/PreInvocation; add a generic JSON hooks.json writer to hookWriters and enable partHooks for agy in agentAllSpecs; document Antigravity Remote Control in the phone-driving-local-session kb page. ACCEPTANCE: fake-session unit tests (TestInboxHook* and TestInstallAgentHooks*) pass on Unix and Windows command shapes: one hint per waiting item, items stay pending, silent when empty; kb lint passes.

## Triage, 2026-12-04

Sprint 785's R5 is an unsprinted follow-up (d3139a89); the contract is the existing hooks part. This story adds agy's entry and its envelope shape only. M5 does the same for Muse.

## Closed, 2026-12-06

Closed wontfix, 2026-12-06: not required to set Google's tools up as a person's primary interface to bashy (owner review of Sprint 787, same cut as Sprint 786; plan section 'Door check and rescope, 2026-12-06'). No work was done. A room drives each seat's turn itself, so chat and meet do not depend on a hint inside an open agy session. Refile if people ask for it.
