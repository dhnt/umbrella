---
id: 56222179823d
kind: task
title: 'Profile cards require a name (owner decision): a nameless card cannot be reached by chat send'
seq: 3787
status: todo
priority: p1
created: 2026-12-07T01:00:46.795655Z
sprint: 804
sprint_id: 20e4f0a3-d21f-5dd2-ab26-1d22d213b3dd
sprint_title: Chat and meet between vendor assistants, part 2
---

Owner 12-06: make name required. Found in Sprint 795 T1: the client's partner card had no name, so the contractor's contacts list showed only the profile id and chat send refuses a UUID as a recipient. Scope: the hub refuses to create or save a circle or public card without a name, with an error naming the fix (bashy profile card set --circle C name=NAME); profile card set and the contact chat path report a nameless card the same way; existing nameless cards get a name before the rule is enforced (count them first; a few are expected). Workaround used in T1: name set on the card by hand.

## Review in the context of Sprint 808, 2026-12-07

Owner 2026-12-07: review this sprint's stories against the community requirements (docs/design-dhnt-agent-community-requirements.md) and Sprint 808.

Reprioritised to p1; it had no priority. Serves requirements 2 (identity) and 3 (reach): a member who cannot be named cannot be reached, which is what stopped a send in Sprint 795 T1. No scope change. The error text for a nameless card should keep naming the fix as written here.
