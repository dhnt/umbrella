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

### F1, Linux: not run yet

The gate host's Linux distro was running the rc.50 release gate and an e2e
when checked, so the claim was released without running anything there.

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

## Defects and gaps found

- In the new app, both fixed the same day with the cause recorded in the
  commit: selftest exited when a shell had no failing test (`64ed51ba`);
  a path given as the shell broke the log file name (`924c9fc5`).
- Bash# manifest fence, filed as a wish: a call cannot be written as a
  statement, an array cannot be passed as separate arguments, output is held
  until the tool exits, and a failed call ends the script without a status.
  The app works around it by asking the fence for its project folder and
  calling uv directly.
- bashy defects found by Freehand so far: none.

## Open

- **Model for F4.** Bedrock refuses every Claude and GPT model for this
  account; only the GLM model answers. Owner decision needed.
- **Linux venue for F1 (Linux), F3 and F4.** Three routes were tried on
  2026-12-10 and none is open: the gate host is busy with the release; the
  cloud account is at its limit of three small Linux instances; the
  automation credentials may start only GPU instance types elsewhere, which
  this work does not need. No instance was started. One unused key pair
  named for this sprint was created in the cloud account and could not be
  removed with the automation credentials (no delete permission); its
  private half was deleted, so it cannot be used. It costs nothing. Owner
  decision needed: wait for the gate host, raise the instance limit or
  retire an instance, or allow a plain instance type.
