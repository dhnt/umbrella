---
id: a12e6629a03a
kind: bug
title: 'bashy Stage 0 output filter rewrites data piped to programs: credential-shape masking matches mid-word (''desk-...'' as an OpenAI key) and HOME canonicalization applies to every non-terminal stdout'
seq: 4195
status: todo
priority: p0
labels:
    - bashy
    - output
    - redaction
created: 2026-12-12T16:22:23.715365Z
sprint: 847
sprint_id: 11c7a64d-b824-508e-9e0c-bfde8db7e5e7
sprint_title: 'Inherited test failures: bash Bash# Go-interop suite and bashy pre-existing reds, all green'
---

Found in the rc.52 dist (bashy-based image): python3 subprocess.check_output(['/bashy','git','ls-files','-z']) returned 'docs/plan-de[redacted:openai-key].md' for real file names containing 'desk-' + 16 or more token characters; dist's os.utime then failed. BASHY_OUTPUT_REDUCE=off does not stop it: internal/agentos/agentos.go installs the Stage 0 reducer (reduce.CanonicalizeHome + secrets.EnvValueRedactor with ShapeMask) on every non-terminal stdout; yoke pkg/secrets detectCredentialShapes matches 'sk-' anywhere, including inside a word. Two defects: (1) the shape detector must require a token boundary before the prefix (desk-, task- are not keys); (2) data read by a program must not be rewritten: decide from evidence when output is model-visible (agent mode, capture sinks) versus a plain pipe to a program, and keep an explicit off switch that works. Tests: ls-files names with desk-..., a program reading bashy output through a pipe gets the bytes unchanged. dist.py now walks the clone (workaround).
