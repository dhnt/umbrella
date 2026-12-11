---
id: db94360f704a
kind: feature
title: T7 today served at dhnt.io and niwota.info to its signed-in owner, by reference
seq: 3840
status: done
priority: p1
labels:
    - agentic-ux
created: 2026-12-08T14:14:43.917526Z
assignee: claude-opus5.5
sprint: 814
sprint_id: 4cd813d7-aec9-5347-9241-20ab6163f353
sprint_title: 'today: the agentic-era starter apps (today, chat, shopping, tasks), shapeable by a person and a team'
closed: 2026-12-08T17:58:25.545389Z
closed_by: claude-opus5.5
---

Release scope (owner 2026-12-08): today only on assistants that render inline web apps. For T7 that is the hosted gateway's today tool with the ui://dhnt/today card for card-capable clients (ChatGPT, Claude web/desktop connecting to dhnt.io); other clients get the sections as text with the not-supported-yet note. The signed-in dhnt.io/niwota.info home page: decision pending with the owner (kept out of the release unless confirmed).


Accepted 2026-12-08 (manager): merged to cloudbox dev (run #24, rebased onto dev with the route goldens). Gate host, dev + T7: the hosted API, auth, database, handlers, server and util packages all pass (node 22 venue). The signed-in dhnt.io/niwota.info page is kept in this release (owner's original scope: today is the main entry when signed in). Ships with the next hosted release.
