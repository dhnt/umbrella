---
id: 76350fae4955
kind: bug
title: bashy serve --help starts a server on a socket named --help instead of printing help
seq: 4033
status: todo
priority: p1
labels:
    - serve
created: 2026-12-10T21:37:15.885651Z
---

Seen 2026-12-10 on the dev box: 'bashy serve --help' did not print help; it blocked as a running server until stopped. Cause (read from bashy internal/agentos/agentos.go, case serve): the first argument is taken as the socket path with no flag handling, so --help becomes the socket name. Expected: usage text and exit 0, as every other verb; an unknown flag is refused with the usage. Per the owner rule, a legitimate flag refused or misread by a bashy tool is a top-priority defect. Fix with a test for -h, --help and an unknown flag.
