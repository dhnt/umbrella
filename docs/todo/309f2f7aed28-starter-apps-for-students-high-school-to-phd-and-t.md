---
id: 309f2f7aed28
kind: feature
title: 'Starter apps for students, high school to PhD, and their professors: study-group, group-project, course, lab-group, thesis (owner to pick)'
seq: 4063
status: todo
priority: p1
labels:
    - starters
    - students
created: 2026-12-11T06:50:19.266729Z
---

Owner, 2026-12-10: bashy does not compete in the enterprise. It complements Gemini, Codex and Claude on cross-vendor collaboration, and starts with students, from high school to PhD, and their professors, plus family and friends. "We should provide more example apps for facilitating them."

Today's shipped starters: today, artisan, professional, storefront, household, club. Household and club already fit family, friends and student clubs. Nothing is built for study or research work. The team-space skill-script already has a classmates working style.

Proposed starters, for the owner to pick from (each one a shapeable app in bashy examples/, the same shape as club: independent Go module, content as data, a CLI verb per operation, facets for owner and members, a today view, a conform contract):

1. study-group: a problem set or homework shared by classmates: items, who is on what, worked notes, questions for the group. Members shape it; everyone approves (classmates style).
2. group-project: a class project for a small team: deliverables, deadlines, who owns what, files and links, a weekly check-in.
3. course: a professor's or teacher's course page: syllabus, assignments with due dates, announcements, office-hour bookings. Students are members; the teacher owns and approves.
4. lab-group: a research group of a professor and graduate students: reading list, experiments log, meeting notes, who is writing what.
5. thesis: one student and an advisor: milestones, drafts, feedback requests and replies.

Each is a team-space case with a different vendor's assistant per person, which is the differentiator. Reuse first: check what club, household, professional, notes, calendar, research, whiteboard and brainstorm already give before writing anything new; several of these may be a club or professional starter with different data.

Not started. Needs the owner's pick and a sprint, after Sprint 837 (the existing starters must work as designed first). The kb recipe create-a-shapeable-app-from-a-brief is the way to build each one.
