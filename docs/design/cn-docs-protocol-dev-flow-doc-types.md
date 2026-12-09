# cn-docs-protocol · 开发流程文档沉淀与类型是否够用

> **tier:** artifact（仓级阶段定稿；**非** standing / protocol；默认不进 R0）  
> **owner surface:** `cn-docs-protocol`（分类与路径闸）；开发环写点正文 → `cn-ai-dev-*`  
> **依据:** P0–P7 已落地 references + evals iter-7（8 题 × n=3 pass）  
> **日期:** 2026-12-10

## 结论

治理用的 **文档类型（tiers）够用**；P7 薄补后不必再扩新 tier。  
开发流程缺口是 **落地四角色 + 写点纪律**（Map / Status / ADR），不是再往 steward 蒸文档物种。

## 类型面（够）

| Tier | 工作 |
|------|------|
| standing | 每会话短命令（可多文件，如 AGENTS + CONSTRAINTS） |
| protocol | 不读会做错的边界 |
| index | Map / Status |
| generated | CI 再生；禁手改 |
| decision | ADR / 难逆 why（落盘根 → 可选 `decision_root`） |
| artifact | 定稿 / 阶段产物（本页所在） |
| unmanaged | notes / distill / intro / 教程等 |

P7 **不扩类型**，只补归类与路径：

| 补丁 | 落点 |
|------|------|
| ops/runbook · onboarding · changelog → 默认归宿 | `references/tiers.md` 常见种类 |
| 可选 `decision_root`；缺文件 ≠ scaffold gap | `references/config-min.md` + resolve |
| 多文件 standing 何时拆 | `progressive-disclosure` |
| 写点 A/B/C ≠ promote | `lifecycle` 硬交接 |
| Changing「难逆决策 / ADR-only」 | `changing-read` |

## 开发流程该沉淀什么（进现有层）

| 产物 | 层 | 何时写 | 谁拥有内容 |
|------|----|--------|------------|
| Constitution（AGENTS / CONSTRAINTS） | standing | 写点 C：政策真变 | `cn-ai-dev-project-context` |
| Map（Flow × Surface × 锚点） | index | 写点 A：verify 后只改触达 | 同上 |
| Status | index | 写点 B：当前片 / 风险 | 同上 |
| ADR + History 索引 | decision | 写点 B：难逆才写 | `cn-ai-dev-decision-docs` |
| 契约 / 测试真源 | 代码 SoT；文档只链 | 契约先于实现 | 域 pack / 机检 |
| Generated 索引 | generated | CI 再生 | 工具链 |
| Review 产物 | `review_root` | 审阅环 | 消费方配置 |
| Pack GUIDE / scenarios | **非**仓 protocol | consume / maintain / edit 分表 | 各 pack |

教程、愿望清单、changelog → **unmanaged**（或发布系统）；禁止冒充 decision / standing。

## 本仓对照（实例，非类型缺口）

| 项 | 状态 |
|----|------|
| AGENTS · MAP · READ-MAP · glossary · STATUS · `.steward/docs.toml` | 已有 |
| `decision_root` / ADR 树 | 未配；难逆决策出现后再养 |
| CONSTRAINTS 拆文件 | 可选；本仓暂可不拆 |
| 仓 READ-MAP「ADR-only」行 | 可跟通用表补一行（非强制） |

## 负空间（不要再蒸进 docs-protocol）

- 实现环 R0–R5 状态机、瘦 Map 字段细则 → `cn-ai-dev-*`
- ADR 最小字段 / decision ladder → `cn-ai-dev-decision-docs`
- 业务 JTBD、域 architecture、skill 产品壳 → 对应 pack / design
- 以「覆盖率」扩写 protocol / standing

## 下一步（按意图）

| 意图 | 去哪 |
|------|------|
| 改代码时文档不飘 | `cn-ai-dev` 写点 A/B + 养 Map/Status/ADR |
| 治理面再动 | 仅 Agent 农场复核 / 宿主 hooks；**不开新 tier** |
| 本页升格 protocol | 须过升格四条件 + 人闸；默认 **保持 artifact** |
