# Sprint 835: cut agent-facing overhead

Owner go, 2026-12-10. Background: `docs/ref-freehand-2026-12.md` (a model
does better with one shell tool, a short description and nothing injected).

## Goal

Less context spent on bashy itself by every agent that uses it, with no
capability removed. Guideline: the UNIX philosophy; every piece stays
self-contained, composable and optional.

## Stories (all in bashy; the todo holds the measured facts and the cause)

| Story | Todo | Worker | Order |
|---|---|---|---|
| H Hints: once per session for real, only on failure | `598b0427` | codex | first |
| M MCP: lean default tool list, full list one option away | `c87b0bf7` | claude | after H lands (same package) |
| K Skill: describe the runtime, long sections on demand | `1c1ca93e` | muse | parallel with H |

No story is split. Each worker verifies the gap in the named code first and
records the root cause before changing anything.

## Acceptance

- H: the cd hint prints at most once per session across separate bashy
  processes; a command hint prints only after that command failed; the
  --json hint never prints for a bashy verb that supports --json; the
  unread-mail notice prints once per session; a report of hints shown
  against followed exists as a command. Each with a regression test.
- M: `bashy mcp serve` with the new lean profile lists the core tools plus
  view-bearing commands only; list_tools reaches every command;
  install-agent writes the lean profile; `--tools all` gives today's list;
  a test pins the lean list's size in bytes.
- K: the always-loaded description is one or two factual sentences; the
  body is description only; long sections live under the existing
  reference and recipes folders; the session routine is one recipe page.
  The trimmed skill ships only after the comparison the todo names
  (conductor runs it; not a worker task).

## Rules

- Workers run `go vet` and `go build -o /dev/null ./cmd/bashy` only. No
  tests on the dev box (owner rule, 2026-12-10); the conductor runs them on
  the gate host.
- Changes land on bashy main, after the rc.50 branch; the release is not
  touched. Umbrella pin bumps wait for the release manager.
- A change under examples/ regenerates the embedded mirror in the same
  commit; a change to a command's help regenerates the skill-help goldens.

## Record, 2026-12-10

- H delivered, bashy `724fd69f`. Owner keeps the dry-run preview hint
  removed.
- M delivered, bashy `bbaaf05d`. Measured from a built binary on the gate
  host: 11 tools in 8,147 bytes with `--tools lean`; 70 in 83 KB by default
  there; 334 in 422 KB with `all`. Not yet verified: a view-bearing command
  showing its card on a vendor surface with the lean list.
- K delivered, bashy `8d21df4a` (SKILL.md 23,976 to 8,138 bytes; description
  1,115 to 252 bytes). Shipped on the tests alone by the owner's decision;
  the model comparison was not run. One existing test failed on the rewrite
  (a required line was missing) and the line was restored before landing.
