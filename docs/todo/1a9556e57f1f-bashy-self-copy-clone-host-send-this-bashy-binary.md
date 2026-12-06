---
id: 1a9556e57f1f
kind: feature
title: 'bashy self copy|clone HOST: send this bashy (binary or source at a commit) to a peer outpost in one subcommand, LAN-direct'
seq: 3766
status: todo
priority: p1
labels:
    - windows
    - outpost
created: 2026-12-06T16:38:18.544848Z
---

Owner request 2026-12-06 (Sprint 795 live T1 prep): there should be simpler built-in support for transferring bashy's own binary or source code between outposts.

What it took today to put the pinned bashy on the Windows test host: cross-build on the gate host, stage the file to its Windows side, scp to the dev box, scp to the target, hash-check at each hop, by hand; one attempt streamed through a WSL ssh wrapper came out 769 bytes short (not reproduced at 64 MB; SFTP was exact).

Wanted: bashy self push HOST [--rev COMMIT|--binary PATH] [--src]
- picks the target's OS/arch from its outpost, builds or reuses a cached build for it (on a build host, not the dev box);
- transfers LAN-direct (mDNS/sshd/SFTP), never through the hub relay; mesh if not on one LAN;
- sha256-verified atomic install with a .previous rollback (the outpost scp --safe semantics), reporting the installed version;
- --src moves the source checkout to the commit (the bashy src upgrade semantics) instead of a binary.
Existing pieces to reuse: outpost scp --safe, bashy self build, outpost bashy, bashy src upgrade.

Owner, 2026-12-06: a subcommand of bashy self, for example `bashy self copy` or `bashy self clone`; the final verb by the usual cold cross-vendor agent poll.

Owner, 2026-12-06 (refinement; this is the preferred design): source first, then the target rebuilds itself.
- Default mode copies SOURCE, not a binary: bashy is already installed on the target, and Go and the toolchains are assumed on every bashy install, so the target builds for its own OS/arch (no cross-build host).
- The source is a flag: the local checkout (the default, including uncommitted work if asked), or a GitHub ref (`--from github:<owner>/<repo>@<branch|commit>`, a different branch included).
- Then the target rebuilds itself (`bashy self build`), swaps the binary atomically with a .previous rollback and reports the new version; its source checkout ends at that commit, so adapters built from it match.
- Binary copy stays as the fallback for a target that cannot build.
- Transport is LAN-direct (or mesh), never the hub relay.
