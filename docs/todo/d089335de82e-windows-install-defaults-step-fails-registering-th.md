---
id: d089335de82e
kind: bug
title: 'Windows install: defaults step fails registering the Today app (''Go source fence requires a nearest go.mod''), pre-existing'
seq: 4036
status: todo
priority: p1
labels:
    - windows
    - install
    - defaults
created: 2026-12-10T21:50:44.129792Z
---

Found by Sprint 832 rc.50 QA (2026-12-10) on the Windows host, scratch profile, documented one-liner '& ([scriptblock]::Create((irm https://dhnt.io/install.ps1))) -NoService -Version v1.0.0-rc.50-dev' under *>&1: install exit 0 and bashy reports rc.50 (dda01aeb), but the defaults step prints '<HOME>/.bashy/src/bashy/examples/today/runner/engine.bsh: polyglot: Go source fence requires a nearest go.mod (or a ~~~gomod fence in the unit)', 'bashy-defaults: cannot register the Today app', 'defaults: not applied (exit status 1)'. Control in the same venue with the promoted v1.0.0-rc.49: identical failure, so pre-existing, not an rc.50 regression. macOS and Linux register the Today app fine. Note the path is printed in MSYS form (/c/Users/...): the nearest-go.mod walk on Windows likely fails on that form. Root cause first (product, Windows path form in the polyglot go.mod lookup vs. a missing go.mod in the shipped source checkout), then fix with a native Windows test.
