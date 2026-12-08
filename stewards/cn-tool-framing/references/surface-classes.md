# Surface classes

> 消费者是 **开发者或 Agent**，不是点选终端用户。先问 **谁调用、何时知道要调什么**，再选 **一个** primary class。  
> 复合表面（CLI+skill、core+CLI+MCP…）见 `compound-surfaces.md`——本页只定主类与否决。

强度：无标注 = **默认**；标 *启发式* = 可推翻；标 *deep-dive* = 仅深读。

## Clarify first（选类前三问）

1. **谁调用？** 应用代码 · 操作者/CI/壳里的 Agent · Agent 宿主客户端（工具协议）· 模型工作流知识加载器  
2. **调用序列是否在构建期已知？** 已知 → 偏 Library/SDK；开放探索 → 偏 MCP 或 CLI+Agent  
3. **成功长什么样？** 可跑产物（命令/包/工具列表/skill 触发），不是落地页或 waitlist

答不清这三问 → 先补意图，不要并行开三类表面。

## Primary classes（选一）

| Class | 主消费者 | 何时选（默认） | 典型否决 / 改选 |
|-------|----------|----------------|-----------------|
| **CLI** | 操作者、CI、能跑 shell 的 Agent | 要可发现命令、`--help`、exit code、管道组合；无人值守/脚本化 | 只需 `import` 类型 API → Library；只要多客户端统一工具协议且无壳 → 再评 MCP |
| **Library / SDK** | 应用代码（含「写集成」的编码 Agent） | 工作流构建期已知；要类型/编译期失败；高调用量、重试/分页等底座 | 只需终端一次跑通 → CLI；人对着助手探索账号数据 → MCP |
| **MCP server** | 经 Agent 客户端调工具的模型 | 运行时选工具；多客户端/多用户；需委托授权与审计；任务开放 | 单一已知集成 → SDK；已有够用的 CLI/API → **先别上 MCP**（*启发式*：MCP 后置） |
| **Agent skill** | Agent 宿主（渐进披露加载） | 可移植 **工作流知识**（何时做、默认、好输出长什么样）；判断重于裸二进制 | 必须机械否决假完成且不要模型 → Hook/scripts（壳细节交 skillware）；只要确定性命令 → CLI |
| **Companion skill** | 同上，但附着已有 CLI/MCP/库 | **教用法**的次要表面；很少单独当 primary | 若还没有可跑核心 → 先定 CLI/MCP/Library 为 primary |
| **Hook / rule / gate** | 宿主生命周期或 CI | 必须 **机械拦截**（忽略 exit / 路径逃逸风险） | 只需文档提醒 → skill/README；发布拓扑深写 → `cn-delivery-*` |
| **Plugin / pack** | 宿主扩展安装面 | 分发单位=多 skill/命令/连接器打包 | 单文件 skill 即可 → Agent skill；壳内 surface 地图 → `cn-sw-runtime-surface` |

### 可跑产物对照（主类必须能交出去）

| 主类 | 最小可跑形态例 |
|------|----------------|
| CLI | 二进制 / `npx`·`uvx` 入口，`--help` 可用 |
| Library / SDK | 可安装包 + 可 `import` 的公开符号 |
| MCP | 宿主能连上并列出工具 |
| Agent skill | 可安装的 `SKILL.md`（+ 可选 references） |
| Companion skill | 同上，且文档指向已存在的 CLI/MCP 命令 |
| Hook / rule / gate | 能在事件或 CI 上失败并阻断 |
| Plugin / pack | 宿主一键安装单元（含清单） |

## 决策捷径（who × known-at-build）

| | 构建期已知 | 运行期探索 |
|--|------------|------------|
| **应用进程内** | Library / SDK | （少见；仍偏 SDK+薄封装） |
| **壳 / CI** | CLI | CLI（Agent 在终端里试） |
| **Agent 客户端工具槽** | 仍可能 SDK（编码 Agent 写死调用） | MCP |
| **工作流说明书** | Agent skill / Companion skill | 同左（触发靠 description） |

*启发式：* 只为「给 Agent 一个能力」时，**先**找现成 CLI 或直连 API；MCP 在「同一套工具要进多个你不拥有的客户端」时才赚回成本。

## When NOT this steward（改路由）

| 形状 | 去哪 |
|------|------|
| 人登录点选的 SaaS / 桌面窗体 / 托盘应用 | `cn-product-*` 或域 pack |
| Agent **本身**是面向终端用户的聊天产品 | `cn-product-*` / `cn-agent-*`（应用内） |
| 浏览器扩展：给**逛网页的终端用户**装的增强 | 非本面；勿与开发者 CLI/MCP 混选 |
| 已定「做 skill **产品壳**」且主类已是 skill/plugin | `cn-skillware-design`；single/pipeline/platform → `cn-sw-requirements-scoping` |
| 壳内 skills vs hooks vs bin 细表 | `cn-sw-runtime-surface`（本页只到 primary class） |
| 业务 JTBD / 付费证据 / 转化漏斗 | `cn-product-*` |

## 与邻域的海拔

| 本页锁定 | 不在本页 |
|----------|----------|
| 一个 primary class + 否决理由 | MVP 2–4 切刀 → `cut-heuristics.md` |
| 「谁调用 / 是否构建期已知」 | 二次调用等指标 → `metrics-tool.md` |
| 何时不该选 MCP/skill | core+多适配器怎么拆 → `compound-surfaces.md` |
| handoff 前的主类 | Host 投影路径、overlay → `cn-sw-*` |

## Stress

| 压力 | 缓解 |
|------|------|
| 「我们是 AI 产品所以要 MCP」 | 回到三问；已知工作流 → SDK；已有 CLI → 先 CLI |
| 一次想交 CLI+SDK+MCP+skill | 只定一个 primary；其余写入 OOS 或交 R2 复合顺序 |
| Companion skill 当唯一交付 | 没有可跑核心则 framing 不完整 |
| 把 browser extension / SaaS 收进工具主类 | When NOT 改路由，勿硬套 CLI |
| 在此写 hooks 事件名与宿主矩阵 | 停；handoff skillware |

## Don't

- 用安装数/星标代替「谁会第二次调用」（指标见 `metrics-tool.md`）。  
- 为 Cursor/Claude 各写一套主类（宿主差异不改变 primary class）。  
- 把 `cn-sw-runtime-surface` 的 surface map 复制进本页。
