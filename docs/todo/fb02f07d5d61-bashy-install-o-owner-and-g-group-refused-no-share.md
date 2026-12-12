---
id: fb02f07d5d61
kind: bug
title: 'bashy install: -o/--owner and -g/--group refused (''no shared ownership helper''); GNU install documents both'
seq: 4184
status: done
priority: p0
labels:
    - coreutils
    - applet
created: 2026-12-12T14:38:32.054846Z
assignee: codex-gpt6.2-sol
sprint: 847
sprint_id: 11c7a64d-b824-508e-9e0c-bfde8db7e5e7
sprint_title: 'Inherited test failures: bash Bash# Go-interop suite and bashy pre-existing reds, all green'
closed: 2026-12-12T14:58:58.261674Z
closed_by: claude-opus5.5-s838
---

Found 2026-12-12 building the bashy-based official image (Sprint 227): install -d -o 10001 -g 10001 DIR failed in a root RUN step with 'install: -o/--owner and -g/--group (no shared ownership helper) is not supported by pure-Go coreutils'. Applet-flag rule: a legitimate flag refused is top priority. Fix in coreutils install (chown after create, numeric and named owner/group, as root; the usual EPERM message otherwise), tests per flag against GNU install's documented behaviour. The image now uses mkdir -p plus chown -R to get unblocked; that does not replace the fix.
