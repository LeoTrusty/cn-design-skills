# Validate R1 — surface-classes

目标：`stewards/cn-tool-framing`  
正文落地：`references/surface-classes.md`  
允许新建积木：**no**

## Claims → landing

| ID | Claim | Verdict | Strength | Landing |
|----|-------|---------|----------|---------|
| C1 | 选表面前先问：谁调用、构建期是否已知、可跑成功态 | ACCEPT | 默认 | `surface-classes` Clarify first |
| C2 | Primary class 只选一个；复合是次要/顺序（本轮不深写拆法） | ACCEPT | 默认 | Primary 表 + Stress |
| C3 | 消费者=开发者或 Agent；非点选终端用户 | ACCEPT | 默认 | 文首 + When NOT |
| C4 | CLI：可发现命令 / `--help` / exit / 管道；适操作者·CI·壳内 Agent；代价是弱类型 | ACCEPT | 默认 | Primary CLI 行 |
| C5 | Library/SDK：构建期已知工作流、类型与编译期失败、生产集成与高调用量 | ACCEPT | 默认 | Primary Library 行 |
| C6 | MCP：运行时选工具、多客户端/多用户、委托授权；idle 有工具描述上下文成本 | ACCEPT | 默认 | Primary MCP + 捷径表 |
| C7 | 仅为 Agent 开一个能力时 MCP 后置：先现成 CLI 或直连 API | ACCEPT | 启发式 | 捷径表脚注 |
| C8 | Agent skill = 可移植工作流知识（渐进披露），不是「不要模型的确定性门禁」的替代 | ACCEPT | 默认 | Primary Agent skill |
| C9 | Companion skill 教用法，很少单独作 primary；无核心可跑则 framing 不完整 | ACCEPT | 默认 | Companion 行 + Stress |
| C10 | Hook/rule = 机械拦截；Plugin/pack = 宿主分发单位 | ACCEPT | 默认 | 两行 Primary |
| C11 | SaaS/桌面/终端用户聊天产品/面向逛网页用户的 browser extension → When NOT 改路由 | ACCEPT | 默认 | When NOT |
| C12 | 壳内 skills/hooks/bin 地图与 single/pipeline/platform → 链 skillware，不在本页 | ACCEPT | 默认 | 邻域海拔 + When NOT |
| C13 | 可跑产物对照表（每主类最小可交形态） | ACCEPT | 默认 | 可跑产物对照 |
| C14 | who × known-at-build 四格捷径 | ACCEPT | 默认 | 决策捷径 |
| C15 | DevTool「一句话一动词 / 二次调用」 | DEFER | — | → R3 cut / R4 metrics（本轮不写进正文） |
| C16 | core + 薄 CLI/MCP 适配器、agentize monorepo 布局 | DEFER | — | → R2 compound |
| C17 | Go 默认 runtime track / npm·pipx 细则 | REJECT | — | 栈绑架；分发非主类 |
| C18 | MCP dual-era versioning、stdout 污流、十工具上限百科 | REJECT | — | 实现/壳层；非 framing |
| C19 | 转化漏斗、付费证据、JTBD 长文 | REJECT | — | 属 `cn-product` |
| C20 | 「AI 产品所以要 MCP」无三问 | EVAL-ONLY | — | Stress 已覆盖；可进 evals 陷阱 |

## Fork test

去掉 Cursor/Claude/npm/Cloudflare/Go 专有名词后：谁调用、构建期已知、CLI/SDK/MCP/skill 否决仍成立 → **generic**。未建 `providers/`。

## Negatives / 邻域

- 未蒸进 `cn-product-*`  
- 未复制 `cn-sw-runtime-surface` surface map  
- 未削弱 `anti-patterns` / SKILL 短环；仅加深 references  
- Companion skill 升为表内一类（仍强调很少单独 primary）— 与 stub 兼容增强

## 已落地摘要

重写 `references/surface-classes.md`：三问、七类（含 Companion）、可跑对照、who×known 捷径、When NOT、邻域海拔、Stress/Don't。  
过程文件：本 Validate + `sources-r1.md` + `visited-urls.md` + `claims-r1.jsonl`。
