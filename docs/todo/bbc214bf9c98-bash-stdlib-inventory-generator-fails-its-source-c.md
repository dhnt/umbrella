---
id: bbc214bf9c98
kind: bug
title: bash stdlib inventory generator fails its source checksum guard (reviewed go1.27.1 table)
seq: 3621
status: todo
priority: p2
labels:
    - bash
created: 2026-12-04T23:35:11.98743Z
---

Found by Sprint 790 F1 (bash 9b47c19, 2026-12-04). `syntax/gen_go127stdlib.go`
in the bash repository holds a separate reviewed inventory of the public Go
standard-library packages, pinned to go1.27.1 with its own source and
inventory checksums. Running it as the F1 brief asked
(`cd syntax && GOTOOLCHAIN=go1.27.4 go run gen_go127stdlib.go`) selects
go1.27.1 internally, downloads its missing authenticated module-cache sum,
then stops at the source checksum guard:

    actual   db02a61546e9c7241da2e6168313048949ec4f28168adb309a6bdd3f5ac8efc9
    reviewed 76188f97e2bc012cb716a6e21d49ff38858eed94a1845ee3534e74a8208ff291

F1 left the generator and the generated inventory unchanged (as its brief
required); nothing currently fails because of it. Cause not established:
either the go1.27.1 source the generator fetches differs from the reviewed
one, or the generator hashes something host-dependent. Establish the cause
before changing the reviewed value; this is a security-reviewed table, so a
change needs the same second-vendor check F1 had.
