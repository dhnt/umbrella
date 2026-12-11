# Sprint 834 report: Freehand on bashy

Running record. Plan: `docs/sprint-834-master-execution-plan.md`.

## Delivered so far (2026-12-10)

**The benchmark is a Bash# app, not a throwaway script** (owner direction,
2026-12-10): `bashy/examples/freehand/freehand.bsh`, on bashy main at
`924c9fc5`. Freehand is declared in a `pyproject` fenced block and installed
by uv on first use. Verbs: run (Freehand with a chosen shell first on PATH),
`shell`, `selftest`, `smoke`. Register with `examples/freehand/register.sh`.

### F1, offline compatibility, macOS test host: done

`bashy freehand selftest --json`, Freehand source at `c6cf586a`:

| Shell | Passed | Failed | Skipped |
|---|---|---|---|
| GNU bash 5.3.20 | 2247 | 0 | 5 |
| bashy 1.0.0-rc.49 | 2247 | 0 | 5 |

Venue check: with a counting wrapper in front of bashy the suite still
passed 2247, and made 224 `bash -lc` calls. The commands are simple (printf,
echo, short Python heredocs), so this is a shallow test of the shell.

A run on the dev box (by mistake, before the argument check was fixed)
showed 11 failures in provider and sign-in tests. Cause: environment, the
dev box has model credentials set, which those tests read. Not a shell
result; the paired run on a clean host is the valid one.

### F1, offline compatibility, the gate host's Linux distro: done

Run after rc.50 was published and the host was idle (2026-12-10), with the
rc.50 release binary:

| Shell | Passed | Failed | Skipped |
|---|---|---|---|
| GNU bash 5.2.21 | 2245 | 0 | 7 |
| bashy 1.0.0-rc.50 | 2245 | 0 | 7 |

### F2, live smoke, macOS test host: done

`bashy freehand smoke --json`, the Bedrock GLM model through Bedrock's
OpenAI-compatible endpoint: three tasks (write a file, fix a script, count
with a pipeline), each checked by the app.

| Shell | write | fix | count |
|---|---|---|---|
| GNU bash 5.3.20 | pass | pass | pass |
| bashy 1.0.0-rc.49 | pass | pass | pass |

Cost: a few cents. This also confirms the Bedrock route works for Freehand
with the model the account has.

### F3, benchmark setup, the gate host: done

`bashy freehand bench` (bashy main `bcae2167`). Harbor 0.28 with a private
docker client on the podman socket; no system package changed. The reference
agent solves one task (reward 1.0). One Terminal-Bench 2.1 task with the
Bedrock GLM model passes under both shells; the shell seen inside the
container is recorded per trial (GNU bash 5.2.15; bashy 1.0.0-rc.50).
Deviation from the plan: the registry offers Terminal-Bench 2.1 sets, not
Terminal-Bench 4.

### F4, pilot: done, 20 tasks under each shell

Set 1, ten systems-and-security tasks, one run each, the Bedrock GLM model:

| Outcome | Count | Tasks |
|---|---|---|
| pass under both | 3 | nginx-request-logging, sanitize-git-repo, vulnerable-secret |
| pass under GNU bash, fail under bashy | 1 | openssl-selfsigned-cert |
| fail under GNU bash, pass under bashy | 2 | compile-compcert, configure-git-webserver |
| fail under both | 4 | filter-js-from-html, model-extraction-relu-logits, qemu-alpine-ssh, qemu-startup |

GNU bash 4 of 10, bashy 5 of 10.

Set 2, ten code-debugging tasks. The host restarted mid-run (Windows Update,
a planned restart at 01:45 UTC on 2026-12-11; environment, not the runs).
Eight GNU bash results survived; both arms were then run in full as detached
services. The table pairs the two full arms:

| Outcome | Count | Tasks |
|---|---|---|
| pass under both | 1 | pypi-server |
| pass under GNU bash, fail under bashy | 0 | |
| fail under GNU bash, pass under bashy | 1 | schemelike-metacircular-eval |
| fail under both | 8 | circuit-fibsqrt, kv-store-grpc, merge-diff-arc-agi-task, path-tracing, regex-chess, torch-pipeline-parallelism, torch-tensor-parallelism, write-compressor |

GNU bash 1 of 10, bashy 2 of 10.

**Both sets: GNU bash 5 of 20, bashy 7 of 20.** One task of 20 passed under
GNU bash and failed under bashy, and it is classified as noise below. With
one run a task the difference between the arms is within run-to-run noise:
kv-store-grpc passed in the interrupted GNU bash arm and failed in the full
one, with the shell unchanged. The figure supports "no worse", not "better".

Tokens, all pilot runs including the interrupted arm: 60.7 million input
(25.7 million of them cached), 0.65 million output. The harness prints a
cost of about 408 USD, but it prices every token at its built-in frontier
rate (10 USD a million input, 50 output), not the Bedrock rate for this
model. The real charge had not reached the billing report when this was
written; it is the figure to check against the 150 USD budget.

### F5, classification

- openssl-selfsigned-cert (passes under GNU bash, fails under bashy): **noise,
  not the shell.** Five of six checks pass in both arms. The sixth wants the
  expiry date as YYYY-MM-DD from a verification script the model writes. In
  the bashy arm the model's script fell back to printing OpenSSL's raw
  `notAfter=` line; in the GNU bash arm the model formatted the date. No
  command exited non-zero in either arm.
- kv-store-grpc (passed in the interrupted GNU bash arm, failed in the full
  GNU bash arm and under bashy): **noise, not the shell.** The check fails
  the same way in both arms: the model's proto file has no `value` field.
- Commands the model asked for and did not find, set 2: `xxd`, `ps`,
  `pgrep`, `pip`, `pip3`, `git`, `file` under bashy; `ps` and `file` under
  GNU bash. They are absent from the task images, not refused by the shell.
  No syntax error, refused flag or unsupported-feature message appears in
  any bashy log of set 2.

## Defects and gaps found

- In the new app, both fixed the same day with the cause recorded in the
  commit: selftest exited when a shell had no failing test (`64ed51ba`);
  a path given as the shell broke the log file name (`924c9fc5`).
- Bash# manifest fence, filed as a wish: a call cannot be written as a
  statement, an array cannot be passed as separate arguments, output is held
  until the tool exits, and a failed call ends the script without a status.
  The app works around it by asking the fence for its project folder and
  calling uv directly.
- bashy defects found by Freehand: none (offline suites, smoke, and the 20
  pilot tasks).

## Owner decisions, 2026-12-10

- **Model:** the GLM model on Bedrock for F3 and F4. F3 shows its pass rate
  on a few tasks first; if it passes almost nothing, stop and ask.
- **Linux venue:** wait for the gate host until rc.50 is finished. No cloud
  instance.

## Open

- Real Bedrock charge for the pilot, once the billing report shows it.
- The pilot used Terminal-Bench 2.1 sets and one model. A frontier model
  and three rounds a task would be needed for a figure that separates the
  shells from noise; that is the full benchmark, which needs its own go.
- One unused key pair named for this sprint is left in the cloud account;
  the automation credentials cannot delete it. Its private half was
  deleted, so it cannot be used, and it costs nothing.
