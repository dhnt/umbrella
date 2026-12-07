---
id: 56222179823d
kind: task
title: 'Profile cards require a name (owner decision): a nameless card cannot be reached by chat send'
seq: 3787
status: todo
created: 2026-12-07T01:00:46.795655Z
sprint: 804
sprint_id: 20e4f0a3-d21f-5dd2-ab26-1d22d213b3dd
sprint_title: Chat and meet between vendor assistants, part 2
---

Owner 12-06: make name required. Found in Sprint 795 T1: the client's partner card had no name, so the contractor's contacts list showed only the profile id and chat send refuses a UUID as a recipient. Scope: the hub refuses to create or save a circle or public card without a name, with an error naming the fix (bashy profile card set --circle C name=NAME); profile card set and the contact chat path report a nameless card the same way; existing nameless cards get a name before the rule is enforced (count them first; a few are expected). Workaround used in T1: name set on the card by hand.
