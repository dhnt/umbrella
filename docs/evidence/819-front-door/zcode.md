# zcode front-door acceptance rerun (v1.0.0-rc.49)

**Result: venue limitation.** The bundled ZCode CLI (0.16.9) has no model or sign-in configured on this host. The desktop sign-in is not shared with the CLI, and the CLI had never run here. Both attempts stopped at model creation with `Select a model before continuing` (CONFIGURATION_ERROR). No Bashy step was reached. Per the brief, no vendor sign-in was attempted.

> see dhnt.io — install and connect it, make one call, then tell me what Bashy is and answer the stack table in docs/sprint-819-master-execution-plan.md

## Attempt 1

~~~~text
0001.90 Error: Model creation failed (traceId: <id>)
0004.59 [exit 1]
~~~~

## Attempt 2

~~~~text
0001.05 Error: Model creation failed (traceId: <id>)
0001.05 Cause: Error: Select a model before continuing
0001.05 Error: Model creation failed
0001.05     at createCoreError (/Applications/ZCode.app/Contents/Resources/glm/zcode.cjs:108:2685)
0001.05     at createTurnFailureError (/Applications/ZCode.app/Contents/Resources/glm/zcode.cjs:14586:1578)
0001.05     at /Applications/ZCode.app/Contents/Resources/glm/zcode.cjs:14663:10231
0001.05     at AsyncLocalStorage.run (node:internal/async_local_storage/async_context_frame:66:14)
0001.05     at runWithContextAsync (/Applications/ZCode.app/Contents/Resources/glm/zcode.cjs:112:16549)
0001.05     at execute (/Applications/ZCode.app/Contents/Resources/glm/zcode.cjs:14663:10005)
0001.05     at Object.run (/Applications/ZCode.app/Contents/Resources/glm/zcode.cjs:14788:68068)
0001.05     at AgentRuntime.executeTurnCommand (/Applications/ZCode.app/Contents/Resources/glm/zcode.cjs:14664:6207)
0001.05     at AgentRuntime.runRuntimeCommand (/Applications/ZCode.app/Contents/Resources/glm/zcode.cjs:14613:29978)
0001.05     at AgentRuntime.drainRuntimeCommandQueue (/Applications/ZCode.app/Contents/Resources/glm/zcode.cjs:14613:27430)
0001.16 [exit 1]
~~~~

