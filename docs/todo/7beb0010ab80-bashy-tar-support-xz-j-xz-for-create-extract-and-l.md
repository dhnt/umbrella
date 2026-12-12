---
id: 7beb0010ab80
kind: bug
title: 'bashy tar: support xz (-J, --xz) for create, extract and list, like GNU tar'
seq: 4171
status: done
priority: p0
labels:
    - bashy
    - applet
    - tar
created: 2026-12-12T14:07:36.930902Z
assignee: claude-opus5.5-s838
sprint: 227
sprint_id: cc25b800-fc53-5591-affd-5068d8bb3c26
sprint_title: 'Bashy is all you need — a simple offline bashy image: download bashy, bashy image build, bashy podman run your Bash# script with --network=none, on every OS'
closed: 2026-12-12T20:13:45.904926Z
closed_by: claude-opus5.5-s838
---

Owner 2026-12-12: a missing flag is fixed in the applet; adding a toolchain to work around it is not warranted. GNU tar's -J/--xz is a legitimate flag (applet-flag rule: top priority). Found building the bashy-based official image: the pinned Zig archive is .tar.xz and bashy tar only handles -z. yoke cmds/tar; the xz codec github.com/ulikunitz/xz is already in the module graph (tools/pkglist uses it). Tests per flag against GNU tar's documented behaviour: -cJf, -xJf, -tJf, --xz, and auto-detection on extract of an .xz archive if GNU does (it does, with -a/--auto-compress on create and magic detection on extract). Then the build image extracts Zig with bashy tar -xJf.

Delivered 2026-12-12 (claude-opus5.5-s838): yoke d52c6a6b (tar -J/--xz create, list, extract; xz auto-detected on read), the rc.52 yoke pin. go test ./cmds/tar ok at d52c6a6b. Used by the rc.52 image roll to unpack Zig's .tar.xz. Awaits acceptance: Sprint 227 is in the done column.
