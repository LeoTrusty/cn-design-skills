# cn-ai-dev · 真实开发环的出处与可跟踪

> **tier:** artifact（仓级阶段定稿；**非** standing / protocol；默认不进 R0）  
> **owner surface:** 正文 → `cn-ai-dev-*`；路径闸 / 分层 → `cn-docs-protocol`  
> **依据:** `packs/cn-ai-dev/skills/*` + `docs/philosophy.md`；非蒸馏稿  
> **日期:** 2026-12-10

## 结论

真实业务开发环（非蒸馏）里，`cn-ai-dev` **有**出处 / 可跟踪设计。  
标准不是「每句散文学术脚注」，而是：**谁主张 → 锚到哪 → 用什么证据验**。

蒸馏过程的 `docs/distill/sources-*` / visited-urls **不**进本环。

## 四层机制

### 1. 证据出处（验证 / 实现）

| 落点 | 要求 |
|------|------|
| `cn-ai-dev-verification` | 声称 built：`check \| status \| citation`（命令 + exit / 产物路径）；否则 `UNVERIFIABLE`；**Plan ≠ evidence** |
| 三事实 | 执行结束 ≠ 验证结果 ≠ 用户验收；验收不得改写证据行 |
| `cn-ai-dev-impl-loop` | Self-check citations；RED/GREEN 留证据 |

### 2. 需求 / 表面可跟踪（规格 ↔ Map ↔ 契约）

| 落点 | 要求 |
|------|------|
| Map 行 | 最小字段含 `flow-id \| … \| anchor`；**无锚点不加 Map 句** |
| `cn-ai-dev-impl-spec` | 每个 AC 簇绑定 Map `flow-id`；可选 Contract Matrix：`SoT ↔ test/evidence id` |
| `cn-ai-dev-brownfield-align` | 漂移对齐建 UI/契约/测试证据矩阵；无证据 ≠ verified |

### 3. 读作环可跟踪（何时读了什么 / 写回了什么）

| 类 | 点 | 含义 |
|----|----|------|
| 读点 | **R0–R5** | 开场上下文 → 漂移对齐 → 切片 → 验证 → 审阅 → 续跑门槛 |
| 写点 | **A / B / C** | 验证后只回写触达 Flow；审阅后 Status/ADR；政策变才动 Constitution |

对称环：`R0[/R1] → R2 → R3 → 写点 A → R4 → 写点 B`（见 `cn-ai-dev-autonomy-contract`）。

### 4. 章节归属（Heading provenance）

定稿 / 编排回复里，标题标 owning skill（例：验证 / DoD → `cn-ai-dev-verification`）。  
`packs/cn-ai-dev/meta/design-doc-review.overlay.md` 作 Compose 闸：无 skill 标签即失败。

## 其他「出处」相关

| 场景 | 怎么标 |
|------|--------|
| 调研 | `source \| finding \| confidence \| executed?`（`cn-ai-dev-research`） |
| 上下文真源冲突 | Code-first ladder：测试/契约 > 生成索引 > Map/Status > ADR > 长文 |
| 改 AGENTS | Refresh ledger：`retain/rewrite/…` + 理由与证据 |
| 难逆决策 | ADR：verification path + reversal trigger；History 只挂链接 |

## 边界（勿误解）

| 是 | 不是 |
|----|------|
| 业务变更环的证据引用、锚点、flow-id、读写点、标题归属 | 蒸馏 source 清单当日常开发纪律 |
| 可机检 / 可复现引用；否则 `UNVERIFIABLE` | 聊天全文逐段学术脚注 |
| Agent 读 Map/ADR 后：验证证据行与 Map 锚点可回指 | 强制产出里复述全部读过原文 |

## 负空间

- 实现环细则正文 → 各 `cn-ai-dev-*` SKILL（本页只索引，不双写）  
- 受管 md 升格 / 预算 → `cn-docs-protocol`；写点 A/B ≠ promote  
- 蒸馏过程稿 → 各面 `docs/distill/`，禁止冒充本 artifact 或 protocol  

## 下一步（按意图）

| 意图 | 去哪 |
|------|------|
| 跑一条 iterate 时核对 citation / 锚点字段 | `cn-ai-dev-verification` + `impl-spec` + Map 行 |
| 高自治续跑读写作 | `cn-ai-dev-autonomy-contract`（R0–R5 / A/B/C） |
| 本页升格 protocol | 须过升格四条件 + 人闸；默认 **保持 artifact** |
