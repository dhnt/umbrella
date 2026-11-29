---
id: 01a226d4-62d4-7ee0-9481-f53a9cb9811a
seq: 33
form: page
type: gotcha
title: 'Shapeware from a module version: download then build, never go install'
description: 'WHEN you resolve or build a shapeware implementation from module@version (multi-repo surface, pinned source, one-file app dependency): go install PKG@VERSION is refused for any module whose go.mod has replace lines (bashy, outpost, bashsharp); use go mod download -json MODULE@VERSION, take Dir, and run GOWORK=off go build inside that read-only directory. Files in the module cache are read-only with no executable bit, so run scripts as bashy FILE; the copy has no .git, so a candidate work copy still needs a clone. go mod tidy removes a require nothing imports: skip tidy or keep a pkg.go blank import. Measured in Sprint 754 (docs/sprint-754-report.md).'
status: candidate
source:
    tool: claude
created: "2026-11-29T10:23:02Z"
---
