---
id: 2424445bf84e
kind: task
title: BASHY_HINTS=off does not silence the --json hint when a skill-script's inner bashy runs
seq: 3957
status: todo
created: 2026-12-10T10:35:25.14642Z
---

Seen all through Sprint 824 (2026-12-10): with BASHY_HINTS=off exported, 'bashy --bashsharp APP.bsh VERB --json' (and bashy club ... --json) still prints {"kind":"hint",..."that command does not support --json directly"} from the inner $runner (path shown as the full bashy path), although the skill-script handles --json itself. Two defects: the hint ignores BASHY_HINTS=off in the child, and it is wrong for registered skill-scripts that implement --json. Expected: no hint with BASHY_HINTS=off, and none for commands whose skill doc declares --json. Check: BASHY_HINTS=off bashy club today --json 2>&1 | grep -c bashy-hint-v1 prints 0.
