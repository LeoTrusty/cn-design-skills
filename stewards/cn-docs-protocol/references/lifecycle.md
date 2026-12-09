# Lifecycle

受管 docs 的时间轴——**不是**再写一套 modes 表，而是约束「何时允许变厚 / 变薄」。modes 是入口动词；本页是阶段闸。

```text
scaffold (P0 only) → first-green promote → align on drift → optimize forever
```

成功指标跨阶段不变：**默认读集 token↓、假完成↓、双写↓**——不是「文档覆盖率↑」。

## 阶段闸（默认）

| 阶段 | 触发 | 允许写入 | 硬禁止 |
|------|------|----------|--------|
| **scaffold** | 新仓 / AI 自建后首次 docs 治理 | standing **瘦条**（1–3 行/条 + 链）；默认 config；Map/Status **空骨架**（列齐、行空或仅已知 beachhead）；read_map 空壳；可选 `review_root` 占位 | 全仓 architecture 百科/神图进 standing；编造无锚点的 Map 行；一次灌满 protocol；把愿望清单写成「当前态」 |
| **first-green promote** | 行为已有证据（绿测、可跑路径、已 enforce 的契约） | 仅把**已证边界**按升格四条件 + 人闸 promote 进 protocol/standing；补 Map 行锚点 | 把 roadmap / TODO / 「将来要」升格；无证据扩写 protocol |
| **align** | 怀疑文档↔代码漂移，或触达面改了真源 | 以代码 / 测试 / schema / generated 为准；**只改触达**表面；刷新 generated；Status 记分歧 | 手改 generated；散文「盖过」红测；未触达旅程顺手改；用长文补洞代替修代码 |
| **optimize** | 读集胖、超预算、双写、过期 standing | relocate → condense → demote/unmanaged；合并双 home；删错条（仅四由） | 「补全文档覆盖率」扩写；静默涨顶；把 generated 大图默认塞进 standing |

阶段可回退：optimize 后仍可能 align；align 后仍可能 promote——**不可**从 scaffold 直接跳到「写满 protocol」。

## scaffold 清单（P0 only）

一次 scaffold **最多**落地：

1. **standing**：短命令 + 「何时读 Map / protocol / review_root」——无故事、无子系统游记。  
2. **config**：`.steward/docs.toml`（或仓约定路径）用默认键；零覆盖可跑。  
3. **index 骨架**：Map / Status 表头就位；行留空或只填已有 beachhead 锚点。  
4. **read_map 空壳**（若仓用 Changing→Read）：文件存在即可，勿预填臆测旅程。

**不算 scaffold 成功：** 产出了好看的 architecture.md 全文、依赖神图、或「以后用得上」的 protocol 目录灌水。

## first-green promote

「first green」= **已有行为证据**，不是「第一次想到边界」。

| 证据例 | 可 promote？ |
|--------|----------------|
| 相关测绿 / CI 闸已拦错路径 | 边界可提案升格 |
| OpenAPI/Proto 已表达且机检覆盖 | 优先 **automate**；散文不升或只链 |
| 仅设计稿 / 口头约定 / 愿望 | **否** → unmanaged 或 Status |

每条升格仍过 `tiers` 四条件；`promote_requires_human=true` 时停提案。  
Map 行：有真实路径/契约锚点才填；禁止为「看起来完整」补假行。

## align on drift

1. 列漂移表：触达路径 × 文档 home × 机检真源。  
2. **真源阶梯**（见 `tiers`）：P0/P1 赢过散文。  
3. 只回写触达的 standing/protocol/index；generated **重跑**不手改。  
4. 冲突记 Status/decision；禁止用新散文覆盖红测结论。

### 与 `cn-ai-dev` 写点交接（硬）

| ai-dev 写点 | 允许动 | **不等于** |
|-------------|--------|------------|
| **A**（verify 后） | 触达 **index**（Map 行/锚点） | promote / demote `protocol`·`standing` |
| **B**（review / 难逆） | **Status**；有则 `decision_root` 下 ADR | 把实现游记升格进 protocol；跳过人闸 |
| **C**（政策真变） | Constitution **短条**提案 | 同回合灌 architecture / runbook 进 standing |
| **Align** | 漂移表 → 触达 index 回写 | 散文盖过红测；顺手升格未证边界 |

**升格/降级协议面**只走本 steward（`promote` / `demote` + 默认人确认）。实现环 **消费** resolved 路径与 Changing→Read，**不拥有**治理正文。

## optimize forever

默认动作序与 `budgets` 一致：

1. **Relocate** 错层内容到正确 tier / 唯一 home。  
2. **Condense** 仍属本层但可更短。  
3. **Demote** 机检已能表达、或不再改行为的条 → unmanaged / 降 tier。  
4. **Raise ceiling** 仅显式 + 理由（禁止静默）。

度量：受管默认读集行数/token、双 home 数、超限文件数——**下降**才算优化成功。

## AI 自建仓后的调优环

支持「AI init 项目 → 再调 docs」——但必须分期，禁止 Day-1 写百科：

```text
AI bootstrap 代码
  → mode=scaffold（本页 P0）
  → 实现 / 测绿
  → mode=promote（仅已证边界）
  → 日常改动：ai-dev 触达 index；漂移则 align
  → 周期性 optimize（预算红 / 读集胖时）
```

| 可以 | 不可以 |
|------|--------|
| init 后立刻 scaffold 瘦 standing + 空表 | init 同回合灌 architecture 神图进 standing |
| 绿测后 promote 薄 protocol | 把生成依赖图默认贴进 R0 |
| ingest 人手 md → ledger 提案 | 目录落在 protocol_roots 就当已升格 |
| optimize 删双写、demote | 以「覆盖率」为由扩写 |

## 与 modes 的关系

| modes 动词 | 主要落在阶段 |
|------------|----------------|
| scaffold | scaffold |
| promote | first-green promote（亦可后期局部 promote） |
| align | align |
| optimize | optimize |
| ingest / classify-only | 横切；不独占阶段，但 **不得**在 scaffold 阶段借 ingest 灌满 protocol |

## Don't

- scaffold 一次写满 protocol = 反模式（见 `anti-patterns`）。  
- 把「AI 生成了长 architecture」当成 promote 完成。  
- optimize 阶段新增大段 standing「方便以后」。  
- 跳过 first-green，用愿望清单填 Map。
