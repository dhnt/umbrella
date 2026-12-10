---
id: 87d3f426e94e
kind: feature
title: 'Gateway calls run under one gate at the bashy shell: subshell per call, cap follows child processes, no PATH, external tools only under contain, dry run before approval'
seq: 3902
status: done
priority: p0
labels:
    - security
    - gateway
    - mcp
    - outpost
created: 2026-12-09T19:25:52.67348Z
assignee: claude-opus5.5-s822
sprint: 822
sprint_id: c9b5c298-aab3-5908-9b31-96f5dabe548f
sprint_title: Vendor assistants reach outpost tools (TaaS) and today push
closed: 2026-12-10T03:02:39.202128Z
closed_by: claude-opus5.5-s822
---

Build the gate of docs/gating-model.md and docs/design-agent-identity-chain-taas.md section 5 for calls that reach an outpost through the gateway (vendor assistants via the dhnt connector; `bashy mcp serve --outpost`, sync and pull routes). Sprint 788 T5 (09cb1ed176e9), which would have built it, was cut on 2026-12-06; this story takes it up.

## Gap (source check, 2026-12-09)
- The outpost's `run_tool` (internal/agentos/mcp_gateway_commands.go) calls the userland dispatcher directly and starts bashy verbs as a child `bashy VERB` process. Neither passes the shell's ExecHandler ring, so the existing effect cap (advice.CapFrom / CapExecHandler, as used by @guard, dag and autopilot) never applies to a gateway call.
- That cap is held in the process context only. A command that starts another process (`rc.StartCommand` in coreutils) starts it with no cap, so a capped shell does not check what the child runs.
- Today the chat route gates only destroy, spend, cred and priv effects of the named command, by sending them to approval.

## Owner decisions (2026-12-09)
1. Every gateway call runs in a bashy subshell with the full handler ring, under a cap taken from the caller's grant. Every command, including those started by another command, is checked.
2. Groups by impact (the cap), from the effects commands already carry:
   - read and pure: run;
   - bashy records (todo, sprint, kb, mb, inbox, notify, ...): run, audited;
   - file changes on the machine, acting outside the machine or costing money (send, publish, model spend, remote), running code or services: approval;
   - delete (rm, shred, dd, truncate, unlink, kill), permissions and privilege (chmod, chown, chgrp, chcon, install, mknod, newgrp, renice), secrets (env, printenv, secret, login, account, ask): never from a gateway call; run them at the machine.
   Overwriting writers (cp, mv, tee, sed -i, patch) count as file changes. A read-only subcommand list per verb narrows effects (as atlas readOnlySubcommands does today).
3. (a) No PATH for gateway calls: only bashy's built-in userland, bashy verbs and registered commands with declared effects run. Any other program is refused, and the refusal names the fix.
4. (b) External tools (toolchains, builds, interpreters) run only under `bashy contain --net deny --dir WORKDIR`, where WORKDIR is a workspace the owner allowed, never home. Package caches are mounted read-only; a call that needs the network asks for approval. macOS uses the native Seatbelt backend; Linux uses bashy's image; Windows fails closed (no toolchains from a gateway call). `bashy oci` stays an option where podman already runs, not the default.
5. (c) Dry run first for every call beyond reads and bashy records: the dry run's plan (commands, effects, files) is what the approval shows, the approval binds to that plan's digest, and only that plan runs. A command with no preview says so in the plan and still needs approval. Never-group calls are refused without a dry run.

## Mechanism
- The gateway path builds the subshell with CapExecHandler outermost and the gateway cap in context.
- The cap crosses process boundaries: the shell exports it in the child environment, every bashy entry point (bashy, its userland names, bashy VERB) reads it at start and checks its own effects before running, and a child can only narrow it, never widen it.
- PATH resolution under the gateway cap is limited to bashy's own image and registered commands.
- The group table is data (YAML in bashy defaults), shapeable, with defaults derived from atlas effects.

## Acceptance
- From a gateway call: rm, `xargs rm`, `find -delete`, `timeout rm`, `sh -c 'rm ...'`, `env rm` and an unregistered program on PATH are each refused with the fix named; `python -c` without contain is refused; under contain it can change only WORKDIR.
- `sprint board`, `todo list`, `todo add` and `mb send` still work; a file change, an outbound send and a build each produce a dry-run plan and wait for approval, and the approved plan runs once.
- A child process cannot widen the cap (test with a crafted environment).
- The person's own terminal is unchanged.
- Gate: bashy tests plus a live check from a vendor assistant on the dev box.

Lands after the rc.49 tag (security change to process start; not in the release candidate). Until then the chat route keeps today's rule (destroy, spend, cred, priv go to approval).
