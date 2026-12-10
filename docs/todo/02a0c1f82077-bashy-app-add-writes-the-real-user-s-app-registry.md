---
id: 02a0c1f82077
kind: bug
title: bashy app add writes the real user's app registry whatever BASHY_HOME or XDG_CONFIG_HOME says
seq: 3928
status: todo
priority: p2
labels:
    - apps
    - tests
created: 2026-12-10T03:49:45.901391Z
---

Found in Sprint 823 B3 validation. BASHY_HOME=$H XDG_CONFIG_HOME=$H/config bashy app add club --type shaped --source DIR writes ~/.config/bashy/apps/club.yaml (the managed checkout does go under $H). So a test cannot isolate an app registration: the starters' CLI tests registered into the dev box's real registry (five stray entries pointing at deleted temp dirs, removed by hand), and setting HOME instead rebuilds the Go module and build caches under the fresh HOME (1.5 GB measured for one starter script run). Expected: the app (and command) registry follows BASHY_HOME, or honours XDG_CONFIG_HOME, so tests and throwaway homes stay contained. Then restore the default-console-URL step in the starters' TestCLIFacets (removed in bashy 3541866e).
