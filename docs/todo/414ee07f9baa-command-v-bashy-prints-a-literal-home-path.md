---
id: 414ee07f9baa
kind: task
title: command -v bashy prints a literal $HOME/... path
seq: 3958
status: todo
created: 2026-12-10T10:35:25.692074Z
---

Seen 2026-12-10 by the Sprint 824 kb validation agent: in a bashy shell, command -v bashy printed '$HOME/.local/bin/bashy' with $HOME unexpanded (display redaction leaking into a value), which broke a PATH wrapper script under conform --fresh-home. Expected: an absolute path, as POSIX command -v prints. Check: [ -x "$(command -v bashy)" ] succeeds.
