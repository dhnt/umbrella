---
id: be898a1835a0
kind: bug
title: 'bashy self image from a Windows client: /bashy not executable in the image (COPY without --chmod)'
seq: 3476
status: todo
priority: p1
labels:
    - windows
    - oci
reporter: claude-opus5.5
created: 2026-12-02T23:19:05.080405Z
---

`bashy self image` run from a Windows client builds an image whose /bashy is not executable, so every run fails: `crun: the path /bashy exists but it is not executable`.

Found 2026-12-02 during the native Windows tier3 for promoted v1.0.0-rc.45 (Sprint 770 R), on the gate host (the offline Windows QA host's substitute), using the dedicated gate podman machine.

Root cause (product defect, pre-existing since 3921544a 2026-09-20): `scratchContainerfile` in internal/agentos/self_image.go writes `COPY bashy /bashy`. COPY takes the mode from the build-context tar, and the Windows podman client tars the context without Unix exec bits. The `copyFileMode(..., 0o755)` on the Windows filesystem cannot carry the bit. Evidence: the exported image lists `-rw-rw-rw- bashy` when built from Windows and `-rwxr-xr-x bashy` when built from WSL Linux, with the same release and the same binary size (237401807 B). rc.41's Windows tier3 used an image built another way (tag form `v1.0.0-rc.41-dev-linux-amd64`), so this path was never exercised.

Fix where it lives: `COPY --chmod=0755 bashy /bashy` (buildah/podman support it). Add a Windows test that builds the scratch image from a Windows client and runs `--version`, or a unit test asserting the Containerfile sets the mode.
