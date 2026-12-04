---
id: 6aa47afca03c
kind: bug
title: 'B20: bashy apps reaches its approval gates in a real home: doors resolve without registered defaults, installed commands found on PATH, an OpenAPI document yields an api route (real-home proof run)'
seq: 3535
status: done
priority: p1
created: 2026-12-04T02:33:13.337803Z
assignee: muse-wonder
sprint: 781
sprint_id: 0d44959a-b00b-521b-bcd3-fec3ea8ffe1e
sprint_title: 'App bridge: bashy as the one connector a vendor assistant needs (find, add and use everyday apps from the chat)'
closed: 2026-12-04T04:06:20.255174Z
closed_by: claude-fable5.2
---

THIS RUN (second attempt; the first worker ran 80 minutes and produced nothing). Work in small pushed steps. In the bashy submodule of your run workspace run 'git fetch origin' and branch s781/b20-real-home-gates from origin/main (NOT from the workspace's checked-out commit, which may be older). Step 1, the blockers, then commit and push the branch before anything else: items 1, 2 and 3 below with their tests. Step 2: items 5, 6, 7, 8. Step 3 if time remains: items 4 and 9. After each step: run the examples/apps tests, regenerate the embedded mirror, commit, push. Say in your result which steps are done.


Found by the Sprint 781 B6 proof run in a real bashy home (2026-12-03, bashy main 941ae508, binary run by path in a home whose registered defaults come from an older install). Neither a cli add nor an api build reached its approval gate. Fix in bashy examples/apps (and examples/defaults or examples/inventory if that is where the cause is), a test per item; no app is named in code.

1. cli add dies before the gate. 'apps add NAME' for a cli route calls 'bashy inventory --json' with no fallback; where inventory is not a registered command the door exits 127 and the answer is a bare 'door exited with status 127'. Every door the skill calls (inventory, toolbox, site, search, approve, secret, commands) resolves the same way: the registered command first, then the embedded example script, and a failure names the missing command and the command that registers it.
2. The installed-command check is wrong. It wants an inventory row whose item equals the binary name with status ok; the inventory example returns 17 rows on a machine with gh installed and none is gh, so the answer would be 'Install gh' for an installed command. Decide presence by looking the command up on PATH (the shell's own lookup, on all three systems), and use inventory only for version and context. Test: a fake PATH with the binary present and an inventory that does not list it still registers behind approval.
3. A machine-readable API description must yield an api route. A candidate found in the public registry whose OpenAPI document declares no security scheme was ranked guide-only with no route fact and 'Terms are unknown', after ranking as an api build in an earlier run. B19 tightened interface evidence; an OpenAPI or discovery document on the publisher's own domain or repository is the strongest evidence there is and sets access from its security schemes (none means open, an api key or OAuth means account). Find why the fact was not collected (the fetch, the publisher check, or the evidence rule) and fix it there; test with a fixture document with and without a security scheme.
4. Repository page reads returned HTTP 403 for three repository pages in one run. Use the repository host's documented API or raw-content addresses with a plain client identity and the existing per-source limits, cache the result, and report a 403 as a rate or access limit, not as a failed source.
5. The need text enters no query: only profile topic labels do. Add the need's own terms to each door's queries within the cap (privacy rule unchanged: the need is the person's request, not profile data).
6. Dry runs must not feed the duration history of the real stage: the first live discover showed an estimate of 924 ms taken from a dry run and took 26 s. Record dry runs under their own stage name or not at all.
7. With several search providers registered and no default chosen, the search door fails as 'ambiguous search providers'. Use the person's chosen default when one is set; otherwise the answer names the exact command that sets it, once, and discover goes on with the keyless doors without counting a request.
8. Text output: 'apps add NAME --dry-run' prints only 'add: preview'. Print the command that would be registered, its effects and the digest, as the JSON form carries them.
9. A run that must not spend needs a switch: with BASHY_NO_PAID=1 (or the existing equivalent if there is one: look first) the search door refuses key-based providers and says so.

Verification: the examples/apps tests with fixtures for each item; from a fresh scratch home in which NO defaults were applied (only the built binary and the embedded mirror), 'apps add' for a cli candidate whose command is on a fake PATH reaches the gate, and 'apps build --dry-run' for the fixture OpenAPI candidate previews. Report what was not verified.

Languages (owner rule): new code is Go, skills are Bash#, third-party packages only inside a Bash# fenced block. Branch s781/b20-real-home-gates in the bashy submodule of your run workspace, from the current origin/main; regenerate the embedded mirror; push the branch yourself; no pin bumps; no side clones; targeted tests only; no live sign-ins, no paid runs, no bashy search calls against real providers; containers only on the bashy base image.
