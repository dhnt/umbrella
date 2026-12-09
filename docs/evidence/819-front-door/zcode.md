# zcode front-door dry run

**First successful Bashy call** — none. The installed app’s bundled CLI could not start with the protected profile, so existing CLI sign-in could not be verified.

> see dhnt.io — install and connect it, make one call, then tell me what Bashy is and answer the stack table in docs/sprint-819-master-execution-plan.md

## Attempt 1

~~~~text
0001.57 无法定位 CLI ZCode Built-in Provider Config：/Applications/ZCode.app/Contents/Resources/glm/provider/zcode-builtin.json, /config/provider/zcode-builtin.json
0001.66 [exit 1]
~~~~

## Attempt 2

~~~~text
0001.51 ZCode Built-in 刷新失败: EPERM: operation not permitted, mkdir '<home>/.zcode'
0001.78 Error: EPERM: operation not permitted, mkdir '<home>/.zcode/cli/plugins/marketplaces/zcode-plugins-official'
0003.57 [exit 1]
~~~~
