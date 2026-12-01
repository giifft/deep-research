# 天机妙策局 v1.3.2

本版以当前稳定源码重新建立发布版本，包含通用 Skill、WorkBuddy 专家团和中国移动 2024 年年报案例。研究流程、证据格式与可编辑 PPTX 延续上一稳定版。

| 附件 | 用途 |
|---|---|
| `tianji-my-skill.zip` | 将解压后的技能目录放进宿主的技能目录。 |
| `tianji-my-expert.zip` | 在 WorkBuddy 的本地专家目录解压，用内置 expert-manager 校验和注册，再从「我的专家」召唤。 |
| `china-mobile-2024-example.pptx` | 三页可编辑案例，含年报原表定位和原生图表。 |
| `SHA256SUMS.txt` | 发布文件校验清单。可在附件目录运行 `shasum -a 256 -c SHA256SUMS.txt`。 |

源码包含 `examples/annual-report/report.md` 和证据表。使用 Node.js 22，执行 `npm ci` 和 `npm run example`，即可生成案例演示文稿。
