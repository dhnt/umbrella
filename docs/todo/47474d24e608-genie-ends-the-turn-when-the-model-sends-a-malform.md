---
id: 47474d24e608
kind: bug
title: genie ends the turn when the model sends a malformed tool name; it should tell the model and let it retry
seq: 4039
status: todo
priority: p1
labels:
    - genie
created: 2026-12-10T23:43:27.89671Z
---

Seen 2026-12-10 on the gate host, genie on the Bedrock GLM model, agent-bench steer task t1-pivot: after about a minute of work the screen shows 'provider requested forbidden tool' followed by the tool name bashy run together with a sentence of the model's own text (the model wrote prose into the tool-name field), then 'turn ended in 61.4s'. The session then sat at its prompt until the harness budget ran out (1257 s, 0 points, not steered). genie offers exactly one tool and treats any other tool name as a protocol error (ycode internal/harness/provider/provider.go, the forbidden-tool check). Expected: a tool name that is not exactly the one tool is reported back to the model as a failed call with the reason, and the turn continues, within a small retry limit; only repeated failures end the turn, with a message that says so. This matters for mid-tier models, which make this mistake more often. Evidence stays on the gate host under the sprint run folder (screen log of the smoke run). Related: story 43efdae0 (single door for genie).
