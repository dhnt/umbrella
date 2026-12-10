# Sprint 834: Freehand on bashy

Owner go, 2026-12-10: stories F1 to F5, Bedrock as the model route.
Background: `docs/ref-freehand-2026-12.md`. Parent story: todo `e7e1a497`.

## Goal

A list of bashy defects found by a real agent workload, and one parity
figure against GNU bash. Not a leaderboard entry.

Freehand (github.com/microsoft/FreeHand) gives a model one bash tool. It
finds the shell by looking up `bash` on PATH and runs each command as
`bash -lc`, output to a file, no terminal, stdin closed; detached jobs use
`nohup CMD > LOG 2>&1 &`; a timeout kills the process group. bashy is put
first on PATH as `bash` and nothing else changes.

## Non-goals

- No change to bashy to accommodate the harness, beyond fixing real defects,
  each as its own todo.
- No native Windows work (separate story after the Linux result).
- No full benchmark (all tasks, three rounds). It needs its own go.
- No release-train involvement; nothing here gates rc.50.

## Stories

| # | Story | Host (by role) | Model cost | Done when |
|---|---|---|---|---|
| F1 | Offline compatibility: Freehand's own test suite with GNU bash, then with bashy as `bash` | the macOS test host; the Linux distro on the gate host | none | both runs recorded; every test that passes with GNU bash and fails with bashy is named and filed |
| F2 | Live smoke: a few small real tasks with bashy as the shell | the macOS test host | under 10 USD | tasks complete; transcripts kept; shell-caused failures filed |
| F3 | Benchmark setup: Harbor, Freehand's adapter, a way to make bashy the `bash` inside a task container; one task end to end in both arms | the gate host's Linux distro | under 10 USD | one task has a result in both arms; the model route is confirmed |
| F4 | Pilot: 20 Terminal-Bench 4 tasks, GNU bash and bashy, one round each | the gate host's Linux distro, or a cloud Linux instance if the gate host is busy | about 135 USD with a frontier model | 40 runs with logs and results |
| F5 | Classify each task that passes with GNU bash and fails with bashy (bashy defect, missing applet or flag, noise); file each defect by name | the dev box (reading logs only) | none | a table in the sprint report; todos filed |

Estimate basis: the Freehand paper's figures for a frontier model on
Terminal-Bench 4, about 3.40 USD and about 30 minutes a task. Budget for
F1 to F5: 150 USD. Stop and ask at 150.

## Preflight findings, 2026-12-10

- The macOS test host has bashy rc.49 and a system bash 3.2; it needs `uv`.
- Bedrock, automation credentials, both regions tried: every Claude and GPT
  model id is refused ("not available for this account"). Only the GLM
  model answers. A frontier model on Bedrock needs model access enabled on
  the account, which the automation credentials cannot do. This is a
  question for the owner. F1 needs no model; F2 and F3 can use the model
  that answers; F4 waits for the answer.
- Freehand's benchmark adapter forces API-key sign-in and takes an
  OpenAI-style `api_base`; Bedrock's OpenAI-compatible endpoint is the
  route to try first in F3.

## Rules for this sprint

- No benchmark or container runs on the dev box. Take `bashy claim` on a
  host before using it and release it after.
- A red test is investigated before anything is changed: named, venue
  checked, cause classified (product, test, environment) and recorded.
- Freehand's source and task data are downloaded on the test hosts into
  their own directories; nothing from them is copied into this repository.
- Evidence (test output, run logs) stays on the test hosts and is
  summarized in `docs/sprint-834-report.md`.
