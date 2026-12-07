# Sprint 806: self-heal for agents

Filed 2026-12-06 on the owner's instruction, straight after Sprint 805. All
code is in `bashy`.

## Owner direction

bashy is a tool for agents. An agent must be informed, and directed to the
right way to resolve the issue at hand:

1. **Heal first.** What a command needs lives under the bashy home. If it is
   missing or was cleared (a low disk, a deleted checkout), the next call
   repairs it by fetching, rebuilding or registering again.
2. **Fetch by default.** A missing or outdated artifact is fetched without
   being asked; a Bash# skill-script explains how bashy rebuilds itself.
3. **Outpost at pairing.** The agent learns the outpost is old and, with a
   person's approval, brings it level before pairing.
4. **Say where to get help**, and where bashy stands in the dhnt stack, so an
   agent can work with any other agent anywhere.

## What the inspection found

- On a dev box about 30 default commands were registered to scripts inside
  two deleted temporary homes (records dated 2026-11-12). Each exited 127.
  `bashy-defaults merge` kept them as "your own registration".
- A registration is a setting, stored in the config directory; it is not
  cache. The fragile part is the absolute script path it records.
- Adapter resolution prefers the release source under the bashy home over the
  copy embedded in the binary, so that source is the authority for default
  commands and must be kept present.
- A never-paired outpost is reached by neither the hosted rollout nor
  `bashy self update`.

## Design

One rule: **an agent never has to work out the repair.** Either bashy does
it, or bashy names the command.

| Situation | What bashy does |
|---|---|
| A default command's script is gone | Runs it from the release source and repairs the registrations in the background; says so on stderr |
| The release source itself was cleared | Fetches it again, then runs the command |
| The fetch fails | Names `bashy self heal fix` for when the network is back |
| A broken command is not a default | Says bashy cannot restore it; names `bashy commands add` and `bashy commands rm` |
| A newer bashy release exists | Already downloaded and verified (mode `fetch`, now the default); one reminder a day names `bashy self update` |
| The agent does not know what is wrong | `bashy self heal check [--json]`: one row per item with status, cause and next command |
| Safe repairs | `bashy self heal fix` |
| A binary would change | `fix --binary`, `fix --outpost`, `rebuild`: named, never run unasked |
| Outpost never paired and behind | `onboard` names the check before pairing; `fix --outpost` after the person approves |
| More help | kb page `bashy-as-a-tool-install-update-use-diagnose-go-further`, the issue tracker |

`bashy self heal` runs a Bash# skill-script (`examples/self-heal`) from the
copy compiled into the binary, so it works when registrations are gone.

### Fetch or rebuild

Fetching the release is the default: it is the build that passed the release
gate and is verified against its checksums. `bashy self heal rebuild` builds
from source for those who choose it; the result is a development build, to
which the release check does not apply.

## Stories

1. `98b5d37b4894` Run-time heal of default commands; `bashy-defaults` repairs
   and shows `broken`.
2. `7646ad17d744` `bashy self heal`; `fetch` as the default update mode; the
   kb map page with the stack and where to get help.
3. `48c6ef99dfc7` Outpost check before pairing.

## Acceptance

Unit tests for the heal logic and the defaults repair; the existing onboard
and defaults tests; adapter drift; `go vet`; Windows cross-build; and a real
repair on the dev box through the installed binary.

## Not done, and open

- The heal covers front-door calls (`bashy NAME`), not a registered command
  run from inside a shell script.
- What wrote temporary-home paths into the real registry was not traced.
- The self-heal script has no automated test; `fix --binary`,
  `fix --outpost` and `rebuild` were not run.
- No public verb was found that reports the outpost version the hosted plane
  expects. The outpost row compares with the latest public release instead.
- Recording a default's script relative to the release source, so a moved
  home cannot leave a dead path, is still the better end state.
