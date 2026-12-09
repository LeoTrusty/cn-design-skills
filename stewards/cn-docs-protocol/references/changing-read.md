# Changing → Read（读集模板）

把「改了什么 / 要用什么」映射到「打开哪类**受管**文档」。供 R0 / review / align 挂载。

**本页拥有：** 改动/意图类型 → 文档类读集（模板级）；beachhead **read when** 字段。  
**本页不拥有：** 实现环何时强制 R0–R5、写点 A/B 时机、瘦 Map 怎么写——归 `cn-ai-dev-project-context` / `cn-ai-dev-autonomy-contract`（它们**消费**本表与 resolved 路径）。

对齐：**先定意图或脏层 → 再打开 owning 页 → 最后看 diff**；禁止凭记忆审、禁止开场灌全仓 protocol。

## 解析程序（每次挂载）

1. **定 Changing**：改动/意图类型（下表）+ 脏路径 / 触达 Surface / Flow（有则写；无则只按类型）。  
2. **查 Map**：命中触达行 → 取锚点路径；无行 → R0 仍付 standing，**不**臆造 Map 行（缺 beachhead 转 align / 补壳，不灌百科）。  
3. **组成 R0 最低读集**：`standing` +（有则）触达 Map 行 + 下表「开场」列。  
4. **Review / 深读加码**：仅当本轮需要审边界时打开「Review 加读」；未命中类型 **不**打开。  
5. **产出补丁**（见文末格式）；路径须经 `config-min` resolve（`review_root`、`protocol_roots` 等）。  
6. **停**：不加 artifact / unmanaged / distill / 未触达旅程「以防万一」。

**Research 读集（非 Map）：** 纯调研 / 背景对照时，读集 = resolve 的 `research_globs`（非空则用之）；**空数组**则回退 `unmanaged_globs` 命中 ∪ `artifact_root/**`（按需再链 `review_root` / `generated_root`）。**禁止**为调研把 notes / design / intro / distill 登进 Map；research-skill **只消费 resolve 吐出的键**，禁止 toml 有键而 resolve 忽略（dead key）。

## 主表（默认）

| Changing（改动 / 意图类型） | R0 / 开场最低读集 | Review / 深读加读 | 明确不读 |
|-----------------------------|------------------|-------------------|----------|
| **UI 应用行为**（route / modal / 交互） | standing + 触达 Map 行（Surface 锚点） | 相关 protocol（交互/权限边界，若有） | 全仓 architecture 神图；未触达 Flow |
| **无 UI 库**（包 API / 导出面） | standing + 公开入口/测试锚点 | 包合同 protocol（若有）；生成 API 目录只**链** | 手抄生成 catalog；他包 README 旅游 |
| **后端契约**（API / job / event） | standing + **契约真源**锚点（OpenAPI/Proto/…）+ 相关 Map 行 | protocol 中契约纪律（若有）；generated 刷新链 | 用散文复述 schema；未改契约的邻域百科 |
| **Consume：可安装插件/包的公开调用面**（按文档开口 / 跑其编排入口） | standing + 该包 **公开调用说明书**（scenarios 或等价 README 入口） | 该包公开边界/分层 SoT 页，**迷路才开** | 该包 **artifact 定稿树**（如 `docs/design/`）；过程稿（如 `distill/`）；把插件树当仓库 `protocol_roots`；仓级用户文档里对该包的复述索引 |
| **Maintain：该包文档入口**（改调用说明书 / GUIDE / 分层 SoT） | standing + 该包 **分层 SoT** + 触达页 | 本 steward 预算/双 home 闸（若动仓级索引） | 该包全部实现积木/deep-dive；无关定稿全集 |
| **Edit：包内单 skill / 模块正文**（改某一 `SKILL.md` 或等价积木） | standing + **该** skill 正文 + 一层 references + 相关归属表行 | 邻接模块仅当契约交叉点名 | 整包 `docs/` 旅游；全部 sibling 模块；design/distill |
| **受管 md / review 根 / 预算 / 升格** | **本 steward** SKILL + resolved config | `tiers` · `budgets` · `config-min`（按需 `lifecycle` / `diagram-policy` / `progressive-disclosure` / `term-canon`） | 域架构定稿环；业务产品定稿；把插件产品壳细部当仓 protocol |
| **规范术语 / 命名仲裁**（概念冲突、双语写法、公开合同用词） | standing +（有则）`term_canon_path` 触达行 | `term-canon` 准入闸；有 `terminology_path` 且涉译法时再开写法表 | 日常改代码预灌全 glossary；把 steward `surface-terms` 当业务词库 |
| **文档漂移嫌疑** | standing + 嫌疑路径 + **代码/机检** | `align` 模式；`tiers` 真源阶梯 | 只读旧散文「以文档为准」 |
| **难逆决策 / ADR-only** | standing +（有则）`decision_root` 触达索引 | 相关 ADR 正文；Status | 全仓 protocol；把 changelog 当 ADR |
| **包面 / 远程 / 客户端组件…**（仓自有 defensive 表） | standing + 仓内 Changing→Read **命中页** | 同页 review 规则 | 打开未命中的 sibling 页「全读一遍」 |
| **纯研究 / 不问实现** | 可选薄 standing；需要时按 **Research 读集**（上节：`research_globs` 或回退）打开 | 无强制 protocol；无强制 Map | 不灌 Map 全表；**不**为调研新增 Map beachhead；不预读全 `protocol_roots`；不把 research 当实现 R0 |

「仓自有 defensive 表」= 目标仓可维护自己的 Changing→Read 页；**本 steward 只要求**：有表就按表命中，无表用上表通用类型——**不**把某仓的五页规则蒸进本 references。

**Pack 自定义 protocol**（调用说明书 / 分层 SoT）与仓库 `protocol_roots` **分表**：跨仓安装只依赖 pack 树；禁止把 pack 公开面升格进仓 protocol 当双 home。

## Beachhead · read when（路由合同）

Map / READ-MAP 触达行除锚点路径外，宜有 **一行** `read when:`（何时打开该锚点）。  

- 写给「分类器」：具体到改动面 / 意图（例：`read when: 按该包公开 scenarios 开口` / `read when: 改该包 docs 入口页`）。  
- 模糊「帮助文档」→ Agent 乱开或不开；**路由失败先改描述**，再怪模型。  
- 冷读抽查：典型任务下 Agent 打开了什么（可进 evals）。

## 与模块类型（登记什么，不是读全集）

改动类型决定**读什么**；模块类型决定 Map **登什么**（避免按文件夹名硬切 frontend/backend）：

| 模块类型 | Map / 协议倾向登 | 读集注意 |
|----------|------------------|----------|
| 应用端 UI | 旅程 × Surface（含 modal/route-state） | R0 触达行即可；勿登「每个微服务」 |
| 无 UI 库 | 公开入口、兼容面、测试锚点 | 生成目录链 generated |
| 后端服务 | 契约真源 + job/api 旅程 | 散文不赢 schema |
| monorepo 内 pack | pack **公开**调用面路径 + read when | 与仓库 `protocol_roots` **分表**；升级不互相冲掉 |
| 独立小仓 | 瘦 standing + 少 beachhead | scaffold 空表优先于假完整 Map |

## 与 ai-dev 读写点

| 能力 | Owner |
|------|--------|
| 本表模板 + 补丁字段 + 「不读」列 + read when | **本页** |
| R0 强制时机、R1–R5、写点 A（触达 Map）/ B / C | `cn-ai-dev-*` |
| 路径 resolve（standing/protocol/review/decision_root/…） | `config-min` |
| 五层披露 / standing 准入 / 多文件拆分 | `progressive-disclosure` |
| ADR 字段合同 / decision ladder | `cn-ai-dev-decision-docs` |

**交接句（硬）：** 写点 A 更新触达 **index** ≠ `promote` protocol/standing；写点 B 落 Status/ADR ≠ 自动升格边界条文。升格/降级仍走本 steward +（默认）人闸。详见 `lifecycle`「写点交接」。

## 补丁格式（最小 · 可机审）

```text
change: <kind | path-glob | Flow/Surface id | consume|maintain|edit>
dirty: [<paths>]
intent: consume|maintain|edit|other   # pack 相关时必填
read:
  - path: <resolved>
    tier: standing|protocol|index|generated|decision|artifact|unmanaged
    why: r0|review|align
    read_when: <one line if from Map>
skip: [<kinds or globs explicitly not opened>]
config: <resolved docs.toml id or default>
```

多 Changing 命中时：**并集要小**——只并触达相关行；冲突时 standing + 真源锚点优先于散文 protocol。

## Don't

- 未定 Changing / 意图就打开全部 `protocol_roots`。  
- **Consume** 时预读该包 artifact 定稿或全部实现积木「方便全面」。  
- **Edit** 一个 skill/模块时打开整包 docs 旅游。  
- Review 凭记忆、不经本表 / 仓内 defensive 表。  
- 为「完整」预读 artifact 定稿或 distill。  
- 把 pack 公开 scenarios 与仓库 protocol 糊成同一可被冲掉的树。  
- 在本页重写 ai-dev 的 R0–R5 状态机（只链）。  
- 无锚点时编造 Map 行凑读集（见 `lifecycle` scaffold / first-green）。  
- 为「方便以后 research」把 notes/artifact 登 Map；或 toml 写 `research_globs` 却 resolve 不吐 / 消费方硬编码忽略（dead key，见 `config-min`）。
