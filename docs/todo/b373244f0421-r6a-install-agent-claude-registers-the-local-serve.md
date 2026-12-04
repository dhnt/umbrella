---
id: b373244f0421
kind: bug
title: 'R6a: install-agent claude registers the local server for one directory only, and --check then reports it missing'
seq: 3588
status: done
priority: p1
created: 2026-12-04T18:16:35.29585Z
assignee: claude-fable5.2
sprint: 785
sprint_id: c28c2650-f1ea-5c18-8b60-c1b6d8d2d70e
sprint_title: 'Agent-tool bridge method: any vendor surface, Claude as second default'
closed: 2026-12-04T18:30:04.539045Z
closed_by: claude-fable5.2
---

Found by the R6 unattended check, 2026-12-04, macOS, bashy main e5a91954,
throwaway home, the vendor's real terminal agent on the path:
`install-agent claude --all --yes` exits 0 and says the server was registered,
then `install-agent claude --all --check` reports `mcp: missing` and exits 1.

Root cause (product defect, from R3): the installer calls the vendor CLI's
`mcp add` with no scope. That CLI's default scope is one directory: it files
the server under that directory's entry in the home config. The checker reads
the top-level servers of the home config, which is the user scope. So the
person gets bashy in one directory only, and the check can never be green.
The unit test missed it because its fake CLI wrote the top-level entry
whatever the scope.

Fix: always state the scope, `user` for the person's install and `project`
for the checked-in file, on add and on remove. The fake CLI now behaves like
the real one. Acceptance: the R6 terminal-door sequence is green with the
real CLI in a throwaway home; unit tests pass on the gate host.
