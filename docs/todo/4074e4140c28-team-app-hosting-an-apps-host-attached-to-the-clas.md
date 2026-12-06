---
id: 4074e4140c28
kind: task
title: 'Team app hosting: an apps host attached to the class satellite, with push-to-deploy for three teams'
seq: 3768
status: todo
priority: p1
labels:
    - hosting
    - deploy
reporter: claude-opus5.5
created: 2026-12-06T17:03:19.714679Z
---

Owner-approved 2026-12-06 (steps 1-3; step 4 onboarding waits on team names and repos). Three teams develop on their own machines, each with its own GitHub repo, using different AI tools; their apps are served publicly through the class satellite for one to two months.

Design: the satellite stays a thin relay (unchanged, no downtime). A separate cloud host (8 GB, paid from cloud credits) runs an outpost attached to the satellite, one container per team (memory cap, own data volume), each a public app (require_login=false). A deploy watcher on that host polls each team's GitHub main about once a minute, builds the container with podman, starts it beside the live one, health-checks, switches, and keeps the previous image. Teams use only a starter template's dag.md (run, test, deploy = test then git push, status, logs, rollback, url) with one AGENTS.md for any AI tool; no server login or cloud credentials.

Steps: 1 create the host; 2 outpost + podman, pair once with the owner, attach to the satellite; 3 deploy watcher (Bash# skill-script as a bashy service, team list in YAML) + starter template, tested end to end with a throwaway repo (deploy, update, failed deploy kept out of traffic, rollback); 4 onboard the teams.

Finding: bashy infra provision builds satellites only; no mode for a plain outpost host (filed separately).

Status 2026-12-06 (claude-opus5.5): steps 1-3 done. Apps host created (8 GB, credits), outpost paired once with the owner and attached to the satellite; deploy watcher and starter template built (private repos). End-to-end with a throwaway team repo, all through `bashy dag`: first deploy live, update live with /data kept, a crash-on-start commit rejected with its reason while the live version kept serving, rollback live in under a minute. Found on the way: todo 0e3b6769 (p0, pure-Go git lacks ls-remote over ssh), bd2c1026 (wrong --json hint), bcf7cc52 (no outpost-host mode in infra provision). Step 4 (onboard the teams) waits on team names and repos.
