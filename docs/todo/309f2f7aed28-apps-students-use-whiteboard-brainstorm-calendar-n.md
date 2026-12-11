---
id: 309f2f7aed28
kind: feature
title: Apps students use (whiteboard, brainstorm, calendar, notes, board, table, research) work seamlessly in the multi-vendor team workflow; new apps only for confirmed gaps (classes and assignments, student project)
seq: 4063
status: todo
priority: p1
labels:
    - starters
    - students
created: 2026-12-11T06:50:19.266729Z
---

Owner, 2026-12-10: no repositioning; bashy is for everyone, enterprise teams and small business owners included. The focus on students (high school to PhD, and their professors) is only about providing more apps useful to them: "tracking classes/assignments student projects, whiteboard/brainstorm etc (we already have such apps, just need to ensure they work seamless in the agentic multivendor workflow)".

So this is mostly a make-it-work item, not a build-new-apps item.

## Existing apps to bring up to the team bar (bashy examples/)

whiteboard, brainstorm, calendar, notes, board (tasks), table, research, club, household. Several are older than the starter bar and the team space.

For each one, the question is the Sprint 837 team case (story 790c0f68): three people, one vendor's assistant each (Claude, Codex, Gemini), on laptops and phones, one of them the owner of a team space. Does the app:
1. install from the shipped binary and link from the team space;
2. serve every operation as a CLI verb, and so over MCP, to each member's assistant, with the member's identity and scope;
3. show each person the same live state (a change by one is seen by the others);
4. take a wish from any member through any vendor's assistant, verify, and go live on approval, with undo;
5. show the person's side in `bashy today`;
6. pass a conform contract and `bashy shape lint`.

Deliver: a table of app by check with the red cells root-caused, then generic fixes (in the kit, the console or the shape service), never per app.

## Gaps where no app exists (only if the table confirms it)

- classes and assignments: a student's or a class's list of courses, assignments and due dates. Check first whether calendar plus board, or the club starter with different data, already covers it.
- student project: deliverables, owners, deadlines, files. Check first against board and the team space itself.

Build a new starter only for a confirmed gap, with the kb recipe create-a-shapeable-app-from-a-brief.

Not started. After Sprint 837, whose evidence runner (six starters by five steps, and the team scenario) is the tool to reuse here with a longer app list. Public wording stays general: these are examples useful to students, not a product for students.
