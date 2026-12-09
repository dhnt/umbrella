---
id: 5c0897d62300
kind: bug
title: 'outpost service PATH omits the install dir: launchd/systemd daemons cannot find bashy in ~/.local/bin'
seq: 3863
status: todo
priority: p1
labels:
    - outpost
    - release
created: 2026-12-09T02:33:37.030273Z
---

2026-12-08 root cause of today failing on dhnt.io for a paired Mac: cmd/outpost/service.go servicePATH is /usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin:/opt/homebrew/bin; the installer puts bashy and outpost in ~/.local/bin, so anything the daemon runs by name 'bashy' fails (exit 127). The comment claims ~/bin is covered; it is not. yoke 803ef40b fixes registered exec records (bare bashy re-enters self); this todo is the daemon side: put filepath.Dir(self) first on the service PATH, with a test on the rendered plist/unit.
