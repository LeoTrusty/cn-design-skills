# tool-framing 场景（轻输入就够）

用法：复制一块给 `cn-tool-framing`。**不必**预写 MVP/OOS；那些是输出。

负例：带付费漏斗/用户旅程的业务 App → 用 `cn-product`，不要本 steward。

| # | 场景 | 预期主类倾向 |
|---|------|----------------|
| 1 | 本地 git commit 建议 CLI | CLI |
| 2 | 浏览器自动化 CLI + 教 Agent 的 skill | CLI → companion skill |
| 3 | 会议纪要 → action list 可安装 skill | Agent skill → skillware |
| 4 | 内部 API → MCP | MCP |
| 5 | lint 规则包 / SDK | Library |
| 6 | PR 上必须拦的 hook | Hook/rule → 或 delivery |
| 7 | 多 skill 打包给团队 | Plugin → skillware |

开口句模板见 `assets/light-prompts.md`。
