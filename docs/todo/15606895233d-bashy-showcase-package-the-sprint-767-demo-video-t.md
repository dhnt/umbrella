---
id: 15606895233d
kind: task
title: 'bashy showcase: package the Sprint 767 demo-video tooling as a reusable example (owner will use it many times). examples/showcase/showcase.bsh (Bash#, renderer as a polyglot Python fence so it ships embedded; requires has=uv has=ffmpeg): init DIR writes a sample storyboard.yaml (title, people with labels and colors, shots: kind pitch|people|cards|thread|caption|image, on-screen text, narration, seconds) and a short-cut list; preview DIR renders frames plus a contact sheet fast; render DIR [--short] narrates through the narrate door (free local route by default), assembles the mp4 with ffmpeg and labels it a concept draft; publish DIR --to youtube [--privacy unlisted|public] calls bashy google youtube-upload, unlisted by default, public only with an explicit flag and the creator''s approval (bashy approve). Generalize the drawing engine from the private animatic (shot kinds, people figures, cards, the thread banner, auto-shrinking titles) WITHOUT copying any of its text: the sample storyboard is generic. Speakable-text fixes are data in the storyboard, not code. Registered by bashy-defaults; the video-production starter workflow points its storyboard, draft, final and publish steps at it. Test: init then preview and render on a 3-shot sample in the official image (fake TTS), publish dry-run, no-network refusal; finish in minutes'
seq: 3460
status: done
priority: p1
created: 2026-12-02T18:06:54.013308Z
sprint: 767
sprint_id: 4c0e3cf7-4b86-59d3-ae49-0c077e352ddf
sprint_title: 'One world: a mesh of vendor agent UIs on cloudbox/bashy for chat, collaboration and group shaping'
assignee: codex-gpt6.2-sol
closed: 2026-12-02T18:47:44.185321Z
closed_by: claude-opus5.5
---


Conductor (2026-12-02): merged as bashy `fd91b1ad` (`bashy showcase init|preview|render|publish`, storyboard YAML, six shot layouts, narrated full and short concept cuts, unlisted by default; public needs the creator's approval bound to account, title and bytes). The video-production starter points at it.
