# 目标开发仓 · cn-ai-dev 读写 mock（谁产 / 谁读）

> **tier:** unmanaged · 本目录附属  
> **记录日:** 2026-12-12  
> **用途:** 把「`cn-ai-dev-*` 跑在真实开发仓时，磁盘上会出现什么、谁写谁读」落成对照表。  
> **不是:** skill 真源；文件名未写入 `SKILL.md` 的条目标为「形状 / 外围约定」。  
> **真源链:** [`packs/cn-ai-dev/docs/scenarios.md`](../../../packs/cn-ai-dev/docs/scenarios.md) · 各 `skills/*/SKILL.md` · [`scaffold-draft.md`](./scaffold-draft.md)（`.lx/` 外围落盘草案）

## 分层约定（先读）

| 层 | 落哪里 | 谁说了算 |
|----|--------|----------|
| **A · 协议已钉路径** | `AGENTS` / `CONSTRAINTS` / `docs/MAP` / `STATUS` / ADR / 业务码 | 各 skill 正文 + scenarios |
| **B · 编排 Persist** | `docs/design/<change>.md`（或项目约定） | `cn-ai-dev-design` + `commands/design-ai-dev.md`；中间规格以 Heading 收纳 |
| **C · 外围插座（草案）** | `.lx/<change-id>/` 下分文件 | **非** skill 真源；见 [scaffold-draft.md](./scaffold-draft.md)；二次开发可用来满足「Disk artifacts are progress」 |

`impl-spec` / `task-slice` / `verification` / `code-review` 的 Required output 目前是**字段形状**，未钉 `impl-spec.md` 等文件名。mock 里 **B** 与 **C** 是两种合法落盘方式，勿当成已蒸馏进 pack。

---

## Mock 树（单仓 `shop-app`）

```text
shop-app/
│
├── AGENTS.md                          [A]
│     ★ 产: bootstrap → project-context（刷新 / 写点 C）
│     ○ 读: project-context(R0) · autonomy-contract · design
│
├── CONSTRAINTS.md                     [A]
│     ★ 产: bootstrap → project-context
│     ○ 读: project-context(R0) · autonomy-contract(R5 禁降标)
│
├── STATUS.md                          [A]  # 或 ticket header
│     ★ 产: project-context · code-review(写点 B) · brownfield-align(Align)
│     ○ 读: project-context(R0) · design · autonomy-contract
│
├── docs/
│   ├── MAP.md                         [A]  # 业务总图
│   │     ★ 产: bootstrap(种子)
│   │           project-context(触达行)
│   │           brownfield-align(Align)
│   │           verification PASS → 写点 A（只改触达 Flow）
│   │     ○ 读: project-context(R0)
│   │           impl-spec · task-slice · impl-loop(R2)
│   │           verification(R3) · code-review(R4)
│   │           research · brownfield-align · design
│   │
│   ├── MAP.local.md                   [A·可选]  # 多仓/大 monorepo 本仓薄 overlay
│   │     ★ 产: project-context
│   │     ○ 读: 同 MAP 触达读方
│   │     ※ 与 MAP.md：总图 vs 本仓锚点；跨仓勿每仓复制长文
│   │
│   ├── adr/                           [A]  # 与 doc/adr/ 二选一；bootstrap 种子用 docs/adr/
│   │   ├── index.md
│   │   │     ★ 产: decision-docs（+ bootstrap 可留空桩）
│   │   │     ○ 读: project-context(History 指针) · decision-docs · design
│   │   └── 0001-….md
│   │         ★ 产: decision-docs
│   │         ○ 读: decision-docs · project-context · code-review(难逆链) · design
│   │
│   └── design/
│       └── 2026-checkout-coupon.md    [B]
│             ★ 产: cn-ai-dev-design（settled；续跑 patch + Decision delta）
│             ○ 读: design
│             │
│             │  Heading ↔ skill（形状落盘，非独立文件名）：
│             ├─ Clarify / 变更类型        ← change-router
│             ├─ Quantify / 自治预算       ← autonomy-contract
│             ├─ 项目上下文                ← project-context（摘要；真源仍是壳文件）
│             ├─ 调研简报                  ← research
│             ├─ 棕地对齐 / 漂移表         ← brownfield-align
│             ├─ 实现规格                  ← impl-spec
│             ├─ 任务切片                  ← task-slice
│             ├─ 重构波次                  ← refactor-wave
│             ├─ 实现环状态                ← impl-loop（状态；代码在 src）
│             ├─ 验证 / DoD                ← verification
│             ├─ 代码审阅                  ← code-review
│             ├─ 决策 / ADR 指针           ← decision-docs
│             └─ Stress / Pivot / Weakest  ← design
│
├── .lx/<change-id>/                   [C · 外围草案，非 skill 正文]
│   ├── impl-spec.md                   ★ 产: impl-spec     ○ 读: task-slice · impl-loop · verification
│   ├── slices.md                      ★ 产: task-slice    ○ 读: impl-loop · verification
│   │   # 或 tasks.md
│   ├── verification.md                ★ 产: verification  ○ 读: code-review
│   └── review.md                      ★ 产: code-review   ○ 读: design 收口 / 人闸
│
├── openapi/openapi.yaml               [仓约定 SoT 示例；pack 不钉死路径]
│     ★ 改: impl-loop（在 write-set 内；常先于业务码）
│     ○ 读: impl-loop(R2) · verification(R3) · code-review(R4)
│           brownfield-align · research · project-context(只链锚点)
│
├── src/…                              [A]
│     ★ 产: impl-loop（唯一默认改业务码）
│     ○ 读: brownfield-align(R1) · research · verification · code-review · impl-loop(R2)
│
└── tests/…                            [A]
      ★ 产: impl-loop（行为变：RED→GREEN）
      ○ 读: refactor-wave(行为锁) · verification · code-review
```

---

## 按文件：Producer → Consumer

### A · 协议已钉

| 文件 | 产出 skill | 读取 skill |
|------|------------|------------|
| `AGENTS.md` | bootstrap → project-context（含写点 C） | project-context · autonomy-contract · design |
| `CONSTRAINTS.md` | bootstrap → project-context | project-context · autonomy-contract |
| `STATUS.md` | project-context · code-review(B) · brownfield-align | project-context · design · autonomy-contract |
| `docs/MAP.md` | bootstrap → project-context · brownfield-align · verification→A | project-context · impl-spec · task-slice · impl-loop · verification · code-review · research · design |
| `MAP.local.md` | project-context | 同 MAP 触达读方 |
| `docs/adr/*` 或 `doc/adr/*` | bootstrap(空) → decision-docs | project-context · decision-docs · research · code-review · design |
| `src/**` · `tests/**` · 分支 commit | **impl-loop** | brownfield-align · research · verification · code-review · refactor-wave |
| 契约 SoT（如 OpenAPI） | impl-loop（write-set 内） | R2–R4 · align · research |

### B · 编排定稿

| 文件 | 产出 | 读取 |
|------|------|------|
| `docs/design/<change>.md` | **design**（可收纳下表各形状） | design（settled → patch） |

### C · 外围分文件（scaffold 草案；与 B 二选一或并存）

| 文件 | 产出 skill | 读取 skill |
|------|------------|------------|
| `.lx/…/impl-spec.md` | impl-spec | task-slice · impl-loop · verification |
| `.lx/…/slices.md`（或 `tasks.md`） | task-slice | impl-loop · verification |
| `.lx/…/verification.md` | verification | code-review |
| `.lx/…/review.md` | code-review | design 收口 / 人闸 |

写点提醒：verification **默认不写自有协议路径**，PASS 后触发写点 A → `MAP`；code-review 写点 B → `STATUS`（难逆再 ADR）。C 层是把证据/审阅**额外**落成可机检 artifact。

---

## 按 skill 一眼对照

| Skill | 写出到磁盘 | 主要读取 |
|-------|------------|----------|
| **bootstrap** | `AGENTS` · `CONSTRAINTS` · `docs/MAP` · 可选空 `docs/adr/` | （可选）产品 handoff |
| **project-context** | 壳文件触达增量；写点 C | 壳文件 + ADR 索引 |
| **brownfield-align** | 触达 `MAP`/`STATUS`（Align） | 代码表面 + 嫌疑文档 |
| **decision-docs** | ADR 正文 + 索引 | 现有 ADR；research 结论 |
| **design** | `docs/design/*` | 家族合同 + settled 定稿 + 下游 skill |
| **impl-loop** | `src` · `tests` · commit | 本片 Map 行 + 契约 + slice write-set |
| **verification** | 写点 A → `MAP`；（C）可选 `verification.md` | Map · spec/slice · diff · 契约 |
| **code-review** | 写点 B → `STATUS`；（难逆）ADR；（C）可选 `review.md` | diff · verify 证据 · Map · 契约 |
| change-router / autonomy / impl-spec / task-slice / research / refactor-wave / flow-diagram | 形状 → **B** Heading 和/或 **C** 分文件 | 见树内关系 |

---

## 一次 iterate 写序（落盘视角）

```text
bootstrap / project-context  →  [A] 壳文件就位
design（可选贯穿）           →  [B] docs/design/<change>.md
impl-spec → task-slice       →  [B] Heading 和/或 [C] .lx/…/{impl-spec,slices}.md
impl-loop                    →  [A] src + tests + branch
verification PASS            →  [A] 写点 A 改 MAP；（C）verification.md
code-review PASS             →  [A] 写点 B 改 STATUS；（C）review.md
难逆                         →  [A] decision-docs 写 adr + 索引
```

对称读环：`R0[/R1] → R2 → R3 → 写点 A → R4 → 写点 B`（见 `cn-ai-dev-autonomy-contract`）。

---

## 负空间

- 本笔记 **不**把 `.lx/` 说成已进 pack 真源；升格须 distill + OWNERSHIP。  
- **不**要求单仓必有 `MAP.local.md`。  
- **不**在此发明第二份契约目录；SoT 仍一份机检 artifact。  
- 默认停在 ready-for-PR；上生产链 `cn-delivery-*`。
