---
id: 789760b9d2a1
kind: test
title: 'R6: Pilot the method on Anthropic surfaces'
seq: 3549
status: done
priority: p2
reporter: claude-fable5.2
created: 2026-12-04T08:33:13.469818Z
assignee: claude-fable5.2
sprint: 785
sprint_id: c28c2650-f1ea-5c18-8b60-c1b6d8d2d70e
sprint_title: 'Agent-tool bridge method: any vendor surface, Claude as second default'
closed: 2026-12-04T18:30:08.17529Z
closed_by: claude-fable5.2
---

Backlog; depends on R4. Native tools only: terminal, desktop app (chat with the co-working mode, and the agent tab), web chat in a browser, mobile. Not piloted: editor extensions and other third-party hosts, previews (phone-to-laptop control gets a kb page only). One third-party app added and used through bashy alone. Owner does consent clicks only. Acceptance: a dated result per surface in the catalog; cards and mobile elicitation settled.

## Rescoped 2026-12-04: closes on automated evidence

Owner rule, 2026-12-04: specs and assertions are written for autonomous
agents; a person gives go or no-go on budget, result and credentials only.
Sprint 783 closed its pilot the same way. This story therefore no longer
waits on anyone's clicks.

Acceptance, all unattended:

1. Terminal door. On a host that has the vendor's terminal agent, in a
   throwaway home: `install-agent AGENT --all --check` reports not wired,
   `--all --yes` wires it with no other install and no hand-edited file,
   `--all --check` is green, and `--all --uninstall` leaves the home as it
   was. Nothing in the person's real home or account is touched.
2. Remote-connector door (desktop app, web chat, mobile). The Genie suite's
   capability cases, built from this vendor's catalog rows, pass on Windows,
   macOS and Linux (R4), and the hosted gateway answers match the pairing
   contract (R2h).
3. One third-party app added and used through bashy alone: the suite's
   fixture app, on the same three systems.

Not claimed: what each live surface shows on a real account (cards, mobile
prompts). Those catalog rows stay "unverified" with their date. A live look
is an optional check after go-live, recorded in the catalog when someone
does it.
