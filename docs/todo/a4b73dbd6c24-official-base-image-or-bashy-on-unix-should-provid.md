---
id: a4b73dbd6c24
kind: task
title: Official base image or bashy on Unix should provide git (container seats cannot use circle storage today)
seq: 3669
status: todo
priority: p2
created: 2026-12-05T08:04:47.689014Z
---

Found in Sprint 794 (2026-12-05) on the seated starter gate in containers. yoke external/gitscm provisions MinGit only on Windows; on Unix it expects the platform git ('unix hosts use the platform git'). The official base image localhost/bashy-base:v1.0.0-rc.40 ships no git, so a seat run in a container from the official image cannot use circle storage on a Git repository (or anything that runs git). Choice for the release train and the owner: ship git in the base image, or have bashy provision git on Unix as it does on Windows. Sprint 794's gate adds the platform git to its derived test image as a recorded venue step meanwhile. Relevant to the R4b venue choice.
