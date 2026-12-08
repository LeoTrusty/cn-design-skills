# Changing → Read（读集模板）

把「改了什么」映射到「打开哪类**受管**文档」。供 R0 / review / align 挂载。

**本页拥有：** 改动类型 → 文档类读集（模板级）。  
**本页不拥有：** 实现环何时强制 R0–R5、写点 A/B 时机、瘦 Map 怎么写——归 `cn-ai-dev-project-context` / `cn-ai-dev-autonomy-contract`（它们**消费**本表与 resolved 路径）。

对齐 deepseek 式纪律：**先定脏层 / 改动面 → 再打开 owning 页 → 最后看 diff**；禁止凭记忆审、禁止开场灌全仓 protocol。

## 解析程序（每次挂载）

1. **定 Changing**：改动类型（下表）+ 脏路径 / 触达 Surface / Flow（有则写；无则只按类型）。  
2. **查 Map**：命中触达行 → 取锚点路径；无行 → R0 仍付 standing，**不**臆造 Map 行（缺 beachhead 转 align / 补壳，不灌百科）。  
3. **组成 R0 最低读集**：`standing` +（有则）触达 Map 行 + 下表「开场」列。  
4. **Review / 深读加码**：仅当本轮需要审边界时打开「Review 加读」；未命中类型 **不**打开。  
5. **产出补丁**（见文末格式）；路径须经 `config-min` resolve（`review_root`、`protocol_roots` 等）。  
6. **停**：不加 artifact / unmanaged / distill / 未触达旅程「以防万一」。

## 主表（默认）

| Changing（改动类型） | R0 / 开场最低读集 | Review / 深读加读 | 明确不读 |
|----------------------|------------------|-------------------|----------|
| **UI 应用行为**（route / modal / 交互） | standing + 触达 Map 行（Surface 锚点） | 相关 protocol（交互/权限边界，若有） | 全仓 architecture 神图；未触达 Flow |
| **无 UI 库**（包 API / 导出面） | standing + 公开入口/测试锚点 | 包合同 protocol（若有）；生成 API 目录只**链** | 手抄生成 catalog；他包 README 旅游 |
| **后端契约**（API / job / event） | standing + **契约真源**锚点（OpenAPI/Proto/…）+ 相关 Map 行 | protocol 中契约纪律（若有）；generated 刷新链 | 用散文复述 schema；未改契约的邻域百科 |
| **自定义 skill pack 调用约定** | standing + 该 pack **公开** scenarios/README | 该 pack 公开边界页（若有） | 该 pack `docs/design` **artifact**；把 pack 树当仓库 `protocol_roots` |
| **受管 md / review 根 / 预算 / 升格** | **本 steward** SKILL + resolved config | `tiers` · `budgets` · `config-min`（按需 `lifecycle` / `diagram-policy`） | 域 `cn-*-design` 定稿；skillware 全套 Surface 定稿环 |
| **文档漂移嫌疑** | standing + 嫌疑路径 + **代码/机检** | `align` 模式；`tiers` 真源阶梯 | 只读旧散文「以文档为准」 |
| **包面 / 远程 / 客户端组件…**（仓自有 defensive 表） | standing + 仓内 Changing→Read **命中页** | 同页 review 规则 | 打开未命中的 sibling 页「全读一遍」 |
| **纯研究 / 不问实现** | 可选薄 standing | 无强制 protocol | 默认不灌 Map 全表 |

「仓自有 defensive 表」= 目标仓可维护自己的 Changing→Read 页（学 deepseek `defensive-patterns`）；**本 steward 只要求**：有表就按表命中，无表用上表通用类型——**不**把某仓的五页规则蒸进本 references。

## 与模块类型（登记什么，不是读全集）

改动类型决定**读什么**；模块类型决定 Map **登什么**（避免按文件夹名硬切 frontend/backend）：

| 模块类型 | Map / 协议倾向登 | 读集注意 |
|----------|------------------|----------|
| 应用端 UI | 旅程 × Surface（含 modal/route-state） | R0 触达行即可；勿登「每个微服务」 |
| 无 UI 库 | 公开入口、兼容面、测试锚点 | 生成目录链 generated |
| 后端服务 | 契约真源 + job/api 旅程 | 散文不赢 schema |
| monorepo 内 pack | pack **公开**调用面路径 | 与仓库 `protocol_roots` **分表**；升级不互相冲掉 |
| 独立小仓 | 瘦 standing + 少 beachhead | scaffold 空表优先于假完整 Map |

## 与 ai-dev 读写点

| 能力 | Owner |
|------|--------|
| 本表模板 + 补丁字段 + 「不读」列 | **本页** |
| R0 强制时机、R1–R5、写点 A（触达 Map）/ B | `cn-ai-dev-*` |
| 路径 resolve（standing/protocol/review/…） | `config-min` |
| 开场只付 standing+触达 | `progressive-disclosure` |

实现环更新触达 index（写点 A）**≠** 升格 protocol；升格仍走 promote + 人闸。

## 补丁格式（最小 · 可机审）

```text
change: <kind | path-glob | Flow/Surface id>
dirty: [<paths>]
read:
  - path: <resolved>
    tier: standing|protocol|index|generated|decision|artifact|unmanaged
    why: r0|review|align
skip: [<kinds or globs explicitly not opened>]
config: <resolved docs.toml id or default>
```

多 Changing 命中时：**并集要小**——只并触达相关行；冲突时 standing + 真源锚点优先于散文 protocol。

## Don't

- 未定 Changing 就打开全部 `protocol_roots`。  
- Review 凭记忆、不经本表 / 仓内 defensive 表。  
- 为「完整」预读 artifact 定稿或 distill。  
- 把 pack 公开 scenarios 与仓库 protocol 糊成同一可被冲掉的树。  
- 在本页重写 ai-dev 的 R0–R5 状态机（只链）。  
- 无锚点时编造 Map 行凑读集（见 `lifecycle` scaffold / first-green）。
