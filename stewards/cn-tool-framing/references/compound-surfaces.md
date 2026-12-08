# Compound surfaces

> 多个前台、**一个 core**。先在 `surface-classes.md` 定 **一个 primary**，再写次要表面与 **交付顺序**。  
> 本页管 framing 海拔的复合决策；壳内 skills/hooks/bin 细表 → `cn-sw-runtime-surface`。

强度：无标注 = **默认**；*启发式* = 可推翻。

## Clarify first

1. Primary 是否已定？未定 → 回 `surface-classes.md`。  
2. 第二条消费者是否 **多于一类**（人/CI/壳 Agent / MCP 客户端 / 工作流知识）？一类 → 不要为「完整」硬加第二表面。  
3. 第二条交付是 **一条到价值路径**，还是 day-1 就要齐套？默认只要一条。

## 铁律

| 规则 | 含义 |
|------|------|
| **One core** | 逻辑、校验、业务规则、共享 schema **只**活在可单测的 core/lib |
| **Thin adapters** | CLI / MCP / UI 壳 / companion skill **不**复制业务逻辑；只做解析、传输、渲染、教用法 |
| **一致契约** | 跨表面：同名、同限额、同默认、同错误语义（至少在 handoff 里写「必须对齐」） |
| **一路径 MVP** | v1 只保证 **一条**集成面可跑通；第二表面默认 **具名 OOS** 或 phase-2 |
| **表面有主** | 每个暴露 core 的表面点名 owner（人或生成器）；无主 = 缺陷（*启发式*：至少写进 handoff） |

**双写 = 失败形态：** 同一规则在 CLI 写一份、MCP 再写一份 → 必然漂移。

## 常见复合与顺序

| 形态 | Primary → 次要顺序 | 何时用 | 何时不要 |
|------|-------------------|--------|----------|
| **CLI → companion skill** | ① 可跑 CLI ② 再写教 Agent **怎么用** 的 skill | 壳/CI/本地 Agent 是主消费者；skill 不实现逻辑 | 还没有可跑命令就先写 skill |
| **Library-first → thin CLI** | ① lib API ② CLI 只 argv/渲染 | 逻辑会复用、要测、可能再挂 MCP | 「只要一个一次性脚本」仍可 CLI-only |
| **CLI-first → later MCP** | ① CLI(+core) ② MCP 薄适配 | CLI 已是产品；MCP 为后补客户端 | 主消费者已是多客户端 Agent 且无壳 → 可 MCP primary（仍要 core） |
| **Core + CLI + MCP** | 先 **一条**（通常 CLI 或 MCP）可证伪，再加另一适配器 | 明确两类消费者 | Day-1 四包 monorepo「为了架构好看」 |
| **MCP + companion skill** | ① MCP 可列工具 ② skill 写流程/默认/好输出 | 单靠工具名 Agent 会瞎试 | Skill 里重写业务规则（应在 core） |
| **Plugin = 打包单元** | 分发：MCP 连接器 + skill（± commands）同装 | 宿主扩展模型要「一起装」 | 把 plugin 当成第三份逻辑仓库 |
| **Skill + scripts/hooks** | skill 判断；脚本/钩子机械门禁 | 假完成/路径逃逸成本高 | 在本页设计 hook 事件名 → skillware |
| **多宿主投影** | **一份** canonical（skills/MCP 定义）；每宿主只做路径/清单适配 | 要进 Cursor/Claude/… 多处 | 每宿主 fork 一份 skill 正文 |

### Companion / Plugin 分工（海拔）

| 层 | 放什么 | 不放什么 |
|----|--------|----------|
| **Core** | 操作、schema、校验 | `process.exit`、MCP SDK、TTY 提示 |
| **CLI / MCP adapter** | 参数↔core、stdout/JSON-RPC、exit/tool error | 第二份业务 if/else |
| **Companion skill** | 何时调用、顺序、降级、好输出长什么样、指向命令/工具名 | 再实现一遍发送/计费逻辑 |
| **Plugin manifest** | 安装单元、`.mcp.json` 引用、skills 目录 | 密钥；与目录里已有 connector 重复注册同一 URL 时的双工具集 |

*Claude 插件实践：* connector 单独不够；skill 才放 sequence / defaults / good output。  
*SendKit 式：* skill **虚线**依赖 core（说明优先 MCP、CLI 降级），不 import core。

## MVP 切复合（与 R3 衔接）

默认配方（*启发式*）：

1. 选定 primary 可跑形态（见 `surface-classes` 对照表）。  
2. 若 Agent 会用且 primary 是 CLI/MCP → phase-2 再加 companion skill（或 OOS 写重开触发：「Agent 误用率高」）。  
3. 第二条协议表面（另一 CLI↔MCP）等 **二次调用/误用证据** 后再开。  
4. 多宿主投影在 **单一 canonical 已稳** 后再做；勿先复制三份。

反例：**一开始** `packages/{core,cli,mcp,types}` + 远程 MCP + 三宿主 marketplace —— 除非已有多消费者合同，否则视为范围膨胀（写入 OOS）。

## 与邻域

| 本页 | 别处 |
|------|------|
| 复合形态、顺序、双写否决、MVP 一路径 | 主类三问 → `surface-classes.md` |
| handoff 里列出次要表面与 OOS | 切刀细节 → `cut-heuristics.md` |
| 「表面必须对齐」要求 | 宿主路径/overlay → `cn-sw-*` |
| Plugin 当包装 | 业务 JTBD → `cn-product-*` |

## Stress

| 压力 | 缓解 |
|------|------|
| 「Agentize 默认 --both」 | Framing 仍只锁一条 v1 路径；--both 是实现胃口不是 MVP 合同 |
| 每宿主一份改过的 SKILL.md | Canonical + 投影；正文双写禁止 |
| Skill 里贴长 API 伪代码 | 下沉 core；skill 只留触发与步骤 |
| MCP 与 CLI 参数名不一致 | 一致契约；handoff 写死对齐项 |
| 为齐套加上 Obsidian/Web UI 第三壳 | 另消费者才加壳；否则 OOS |

## Don't

- 在适配器里长业务。  
- Companion skill 当唯一交付。  
- 用「完整平台」当 day-1 复合默认。  
- 把 install merge / 宿主 dotfolder 百科写进本页（属投影/发布，非 framing）。
