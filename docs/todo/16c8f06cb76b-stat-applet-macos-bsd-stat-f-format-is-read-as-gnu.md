---
id: 16c8f06cb76b
kind: bug
title: 'stat applet: macOS/BSD ''stat -f FORMAT'' is read as GNU --file-system'
seq: 4067
status: todo
priority: p0
labels:
    - applet-flag
created: 2026-12-11T07:25:39.477145Z
---

Owner rule (agents are the customer): a legit upstream flag refused or misread is p0. On the macOS dev box (bashy dev fd035f0), 'stat -f %Sm PATH' printed file-system info ('cannot read file system information for %Sm') with the hint '-f is --file-system in GNU; BSD's format string is -c/--format'. On macOS, BSD stat documents -f FORMAT (and -t, -x, -L); agents on a Mac write it from what they know. Expected: on darwin (or when the argument looks like a BSD format, e.g. contains %), honour BSD -f FORMAT with the BSD format codes; test per flag against the documented BSD stat behaviour.
