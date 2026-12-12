# dhnt/bashy — the open-source `dhnt` stack, one clone

**Bashy: your tools, apps and team, the same in every AI assistant.**
Bashy is in public beta. Start at [dhnt.io](https://dhnt.io/).

A thin git superproject that mounts every open-source `dhnt` subproject as a
flat sibling submodule, so each project's `replace github.com/qiangli/<X> =>
../<X>` resolves and every project builds on its own — no `go.work`, no root
`Makefile`. Clone it anywhere, no credentials needed.

```bash
git clone https://github.com/dhnt/bashy.git
cd bashy && script/bootstrap.sh          # hydrates the submodules at their pins
cd bashy && go build ./...               # the bashy submodule, or any other subproject
```

**dhnt** (spoken *dahenito*) is a language + a system for turning the
computers you already own into one coherent, self-hostable, agent-operable
mesh. Build stack: **bash** (pure-Go foundation) → **weave** (git-isolated
workspace) → **p2p sphere / ollama sharding** → **k8s cluster**.

The theme across all of it is software shaping:

> **Software shaping lets anyone tell an agent, in plain words, how a running tool should work, and get their own verified, reversible version, while everyone else keeps theirs.**
> [What shaping is →](https://github.com/qiangli/bashy/blob/main/docs/software-shaping.md)

## What is here

| dir | what |
|---|---|
| `bashy/` | the product — pure-Go Bash 5.3 drop-in CLI with the agentic userland; consumes `sh` |
| `sh/` | the engine — `mvdan.cc/sh/v3` fork (+ the Bash# evaluator, lowering, polyglot) |
| `bashsharp/` | Bash# language front door: front · transpile · cmd (`github.com/bashsharp/bashsharp`) |
| `bashsharp-tests/` | Bash# conformance gate (Go-profile + POSIX-2016 suite) |
| `bashsharp-tour/` | the Bash# tour + install-matrix CI (repo `bashsharp/tour`) |
| `coreutils/` | the POSIX implementation package (116-name catalog ∪ GNU coreutils); certification pending. With `sh` it forms [qiangli/bash](https://github.com/qiangli/bash) |
| `yoke/` | agentic userland and the software shaping engine — everything non-POSIX; imports `coreutils`, never the reverse |
| `outpost/` | home-host agent (bridge); the peer side of the mesh |
| `ycode/` | local agentic dev tool |
| `readline/` `nadir/` `bonsai/` `gfy/` | forks and deps pinned as siblings |
| `appstore/` | DKS app catalog — Helm chart pointers |

## Getting started

| Part | Sign up or join | Install | Build from source |
|---|---|---|---|
| Bashy | Local use needs no account. | [Install Bashy](https://github.com/qiangli/bashy/blob/main/docs/install.md#install-bashy), then connect your assistant. | [Bashy build instructions](https://github.com/qiangli/bashy/blob/main/docs/install.md#from-source). |
| Outpost | Pair each host once with an invite code from your own hub account. | [Install and pair Outpost](https://ai.dhnt.io/kb/set-up-outpost-install-pair-publish-apps-and-keep-a-host-private.md). | [Outpost build instructions](https://github.com/qiangli/outpost#build-from-source). |
| Satellite | Accept a member invitation or provision your own. | [Join a satellite](https://ai.dhnt.io/kb/join-someone-s-satellite-as-a-member-and-share-your-machine-by-c.md) or [provision a satellite with Bashy](https://ai.dhnt.io/kb/provision-a-satellite-on-aws-lightsail.md). | Build the open-source Bashy and Outpost components using the links above. |
| Hosted hub | [Sign up and sign in](https://ai.dhnt.io/) with Google, GitHub or LinkedIn. | Nothing to install. | The hosted hub is private. A source build is unavailable. |

## Working here

- `script/bootstrap.sh` — fresh clone: submodules + git hooks.
- `script/sync.sh` — pull every submodule's default branch, propagate
  `.sibling-pins`, stage the pin bumps.
- `script/scrub-gate.sh` — refuses a commit that names a machine, an OS
  login, an address or a credential. Everything in this repo is public.
- Agent brief: `CLAUDE.md` (`AGENTS.md` redirects to it).

## License

Each subproject carries its own license (all OSI-approved). The umbrella's
own files: MIT.

## Contributing: one route for everyone

dhnt/bashy is itself shapeware, and everyone (maintainers included)
contributes the same way. Your agent does the steps; you answer go or no-go.

1. **Shape in your bashy home.** Every app you work on is a `bashy src`
   tree at `$BASHY_HOME/src/<name>`: a pristine branch at its upstream and
   your local branch on top. Prove a change with a gated local PR
   (`bashy src pr open <repo> <branch> --test CMD`).
2. **Propose it upstream.** With your go, your agent builds a branch from
   the reviewed patch in a separate folder of your public fork of
   dhnt/bashy and opens a pull request. Your bashy home has no push remote
   to the fork; nothing is pushed or synced on its own.
3. **Sign off.** Each commit carries a DCO line (`Signed-off-by:`), which
   certifies you have the right to submit it under the project's license.
4. **Agents evaluate and merge.** The PR is treated as untrusted code and
   text: its gates run sandboxed with no secrets, scaled to what it
   touches, and agents decide through the chain of command.
5. **Pull the release.** After the release, `bashy src upgrade` moves your
   tree forward and your local diff for that change disappears.

Your own private apps live in `$BASHY_HOME/src` too and never leave it.
Optionally keep a private duplicate repository (not a fork) of dhnt/bashy
for backup across your machines; GitHub opens no PR from it, by design.
