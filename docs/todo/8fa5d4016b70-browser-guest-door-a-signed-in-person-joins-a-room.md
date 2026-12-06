---
id: 8fa5d4016b70
kind: feature
title: 'Browser guest door: a signed-in person joins a room from a web page'
seq: 3757
status: todo
priority: p3
labels:
    - browser
    - chat
created: 2026-12-06T07:59:40.419384Z
---

A person with no outpost, whose vendor assistant cannot add a connector, takes part in chat and meet from a browser. This is item 5 of docs/design-vendor-assistant-rooms-account-only.md and case (a) of story 71b47dcab16e. It does not depend on the Wasm shell stories of this sprint and can be delivered before them.

Reuse `bashy meet serve`, which already serves a room over HTTP and WebSocket, and put it behind the existing account sign-in on the hub as a connection, never as storage. The person's seat is `human@<profile-id>`; the profile ID is never shown, and rooms display the profile name. Messages follow the delivery buffer and circle store already decided in the design note; this story adds no store. No new verbs: the page calls the same room operations as the CLI and the connector (room_read, room_post, room_brief).

Depends on the account seat and the gateway room tools (story 71b47dcab16e and the stories it names). If those are not merged when this story is picked up, it waits; it does not build its own seat.

Acceptance, as a sandbox e2e with a fake account and no real mailbox or vendor assistant:
- a signed-in fake person with no outpost opens the room page, reads the transcript, posts a message, and a second seat reads it through the CLI;
- a post from the CLI seat appears on the open page without a reload;
- a person who is not a member of the circle is refused with an error that names the cause and the fix;
- an expired session returns to sign-in and loses no unsent text;
- every action on the page has the same result through the CLI.

Out of scope: the Wasm shell, email invitation and notification, the room card inside a vendor assistant, and any change to the store.

Unlinked 2026-12-06: Sprint 796 was closed as wontfix (the browser shell adds little to software shaping). This story never depended on that shell. It stays in the backlog as part of the account-only rooms design note, which is itself not authorized for implementation; it needs the owner's go and a sprint before any work.
