# Design skill contract

每个 **building-block** skill 遵循本契约。Orchestrator（`cn-*-design`）豁免积木表格式，只负责方法与路由——但其 **产出合同** 见文末「Orchestrator 产出合同」。

借鉴（人工拷贝精神，运行时不读）`system-design-skills` 的 contract；本家族独立演进。

## 两 archetype

- **Component** — 可选实现的部分：Options + Trade-offs 表 + Behavior under stress + `references/providers/`。
- **Method** — 方法/纪律：步骤/食谱 + Pitfalls；无 providers（除非平台真改变方法）。

## 目录布局（Component）

```
skills/<cn-name>/
├── SKILL.md
└── references/
    ├── deep-dive.md          # 可选；深度机制
    └── providers/
        ├── generic.md        # 必有；默认答案
        └── <platform>.md     # 按需
```

## SKILL.md 必备（Component）

1. Purpose  
2. When to / When NOT  
3. Clarify first  
4. The options  
5. Trade-offs（solves / worsens / when-to-change）  
6. Behavior under stress  
7. How to apply  
8. Dos and don'ts  
9. Numbers that matter  
10. Choosing a provider（读 `providers/<x>.md`；无文件则 generic）  
11. Related building blocks（写清关系动词）  
12. References  

目标篇幅：SKILL.md 约 1500–2000 词；深度进 `references/`。DRY / KISS / YAGNI。

## Provider 规则

- 默认 generic。用户点名平台再读对应文件。
- **Fork test（distill）**：去掉栈专有名词后 claim 是否仍改变决策？是 → generic；否 → provider；连 options 集合都变 → 新块或拆 pack，禁止塞进 provider。
- frontend 现阶段只维护 `react.md`；不要为空栈建空文件。

## Frontmatter

```yaml
---
name: cn-<abbr>-<block>
description: This skill should be used when…（第三人称、具体触发、略强硬但与兄弟块区分）
---
```

## Orchestrator 产出合同（`cn-*-design`）

编排器不套积木 12 段格式，但必须执行 `meta/REASONING-LOOP.md`，并在 **每次设计回复** 与 **`docs/design/` 定稿** 上满足下列关门条件。

### 与环对齐的强制章节

完整表见 `REASONING-LOOP.md`「强制产出章节」。摘要（Required）：

1. Clarify：假设 + **具名 out-of-scope** + MVP(2–4) + 旅程/屏幕（含空/错/拒或 N/A）
2. Quantify：**数字/预算表**（单位 + 假设）
3. Compose：skill 打标章节；范围内则 **状态三分**、**Catalog + Interaction map**
4. Trade-offs：`Decision | Solves | Worsens | Change it when…`
5. **Stress：故障 × 缓解表**（Weakest 单句 **不能**替代；与 Pivot **分节**）
6. **Pivot：触发列表**（「看情况」不算；勿糊进 Stress）
7. Weakest point（优先钉 Clarify/Quantify 已写张力）+ Skills composed

Settled 文档修订另加 **Decision delta**；默认 patch，禁止无触发全文重写。  
**残壳 settled**（只剩产品/Clarify 等）：先走 `REASONING-LOOP`「残壳 / 截断 settled」A 恢复或 B greenfield（改 draft/supersede）；禁止「补全 settled」+ 假 delta。

### 两遍 Compose

Pass-1 **显式决策锁**与壳 → Pass-2 填积木细节（见 `REASONING-LOOP.md`）。禁止单回合边写边静默翻盘。

### 易丢章节（历史回归；必须显式留块）

下列块在上下文压力下最常被「摘要掉」——编排器收尾前自检：

| 块 | 典型失败模式 |
|----|----------------|
| Stress 表 | 被 Weakest 一句顶替；与 Pivot 糊成一段 |
| Pivot 列表 | 整段省略；被 Stress 兼写 |
| Out-of-scope | 缩成口头禅或消失 |
| Quantify 数字表 | 退化成「要快」；或 **无来源假精确收紧** |
| Catalog + Interaction map | 「用了 Query/BFF=skip」散文 |
| 状态三分 | 实体进 client store / 决策无主 |
| Decision delta | settled 文档被盲重写；残壳却写「先前无决策 → add」 |
| 空/错/拒 | 只剩快乐路径屏幕名（应用分旅程表） |
| Weakest | 只追本轮新热点，丢掉 Clarify 已声明冲突 |

### Pack 特化

各 `cn-*-design` 的 Answer contract **引用本文件 + REASONING-LOOP**，并可追加本域硬闸（如 frontend/mobile 的 Heading provenance、远程 IO skill 名）。禁止删减上表 Required 行。
