---
id: 096eb1839b43
kind: enhancement
title: Show an observed script origin note in bashy approval requests
seq: 3755
status: wontfix
priority: p2
created: 2026-12-06T07:33:17.039279Z
sprint: 800
sprint_id: c4fad6e0-9ee0-502f-9669-1b7873a24a60
sprint_title: OpenWorker adoption trials for bashy
closed: 2026-12-06T07:46:10.541211Z
---

Bashy already binds confirmation to session, arguments and effects (bashy/docs/plan-confirm-approval-bridge.md). An approver, person or agent, sees only argv and effects. OpenWorker adds one fact the approver cannot get from the command text: whether the agent itself downloaded the file the command would run, earlier in the same session. Reference implementation: https://github.com/andrewyng/openworker/blob/83dc779b6e6f36316b4886a7ba460b687d5ae183/coworker/provenance.py (MIT; take the idea, port no code).

## Scope (tightened 2026-12-05 after reading the reference in context)

Display only. When a `@confirm` yield raises an approval for an operation that runs a file a successful download wrote earlier in the same session, the approval carries one extra line, shown by `bashy approve list` and `bashy approve show`.

1. Fixed vocabulary. The line is of the form `PATH was downloaded in this session N commands ago`: local path and age only. Never the source URL, never file contents, never any text authored outside bashy. This is OpenWorker's own rule and it removes the need to sanitize outside text on the approval card.
2. History, not proof. The wording says what was observed; the bytes may have changed since. No digest comparison in this story.
3. Read the existing record; add no store. `bashy/internal/agentos/exechist.go` already writes every dispatched command and its outcome to `yoke/pkg/execlog`. Look the download up there when the approval is raised. Settle first: execlog is sharded by `BASHY_EPISODE`, while `confirmSession` prefers `BASHY_SESSION_CLAIM` before the episode. Use the episode as the lookup key, and when there is none the note is absent.
4. No shell-string parsing. Bashy sees each argv at dispatch, so a small table of output flags is enough. Pilot exactly one fetcher: `curl` with `-o FILE` and `-O`. Pilot exactly one run form: direct invocation of the downloaded path (`./FILE` or its absolute form).
5. The note is outside the decision. It is not part of the token, the argv match, or the allow/deny/single-use rules, which stay as they are.
6. A miss leaves behaviour as it is today. Known misses, stated in the doc and not fixed here: a file reached only through an import or include; a download made inside an opaque child process; any other fetcher or interpreter form (`bash FILE`, `python FILE`).

## Not in this story

- No floor. In OpenWorker the larger half of this feature is a rule that running a downloaded file always goes to a person, over the reviewer model and any allowlist. For bashy that is a chain-of-command policy question (may an agent approver allow a downloaded script, or must it escalate?) and it is the owner's to decide. Record the question in the sprint thread; do not implement it.
- No note for files the agent wrote itself.

## Acceptance

Unit tests next to `confirm_test.go` plus one process-level case beside `TestE2EConfirmYieldApproveResume`:

- download succeeds, then the direct run yields: the approval shows the note, and still shows it after the resume process starts;
- download fails (non-zero exit): no note;
- download made in another episode: no note;
- the note text contains no URL when the download URL carries a query string;
- an allow is still single-use and a deny still persists, with and without the note.

Touches bashy and, if the approval record needs a field, yoke `pkg/ask`: producer pushed first, then the bashy pin.

## Closed without implementation (2026-12-05, owner decision)

Not critical to bashy. A direct run of a downloaded script is an unclassified command and already stops for confirmation inside `@confirm`; the note would only give the approver one more fact, and no failure or incident motivates it. The rescoped design above stays as the starting point if the idea is picked up again. The related question (should running a downloaded file always escalate past an agent approver to a person?) belongs with any later hardening of the chain of command.
