# `cn-ai-dev-research` 链路与适用边界（会话问答）

> **tier:** unmanaged（笔记 / 会话澄清；**非** standing / protocol；默认不进做事 R0）  
> **kind:** Q&A 记忆  
> **用途:** 记住 research 轨在总串图里的位置，以及「PRD 后、开发前」是否仍走 `change-router = research`。  
> **不是:** claim 真源；细节以 pack 正文为准。  
> **记录日:** 2026-12-10

## 仓内真源（链，不双写）

| 意图 | 去哪 |
|------|------|
| Skill 正文 | [`packs/cn-ai-dev/skills/cn-ai-dev-research/SKILL.md`](../../packs/cn-ai-dev/skills/cn-ai-dev-research/SKILL.md) |
| 路由表（research 行） | [`packs/cn-ai-dev/skills/cn-ai-dev-change-router/SKILL.md`](../../packs/cn-ai-dev/skills/cn-ai-dev-change-router/SKILL.md) |
| 场景配方 2.4 | [`packs/cn-ai-dev/docs/scenarios.md`](../../packs/cn-ai-dev/docs/scenarios.md) |
| 跨 pack 总串图 | [`docs/intro/zh/composition.md`](../intro/zh/composition.md) |

---

## Q1：`cn-ai-dev-research` 链路是什么？

**A：** Pack 内靠前调研轨；默认结论停住，不接着改主分支业务码。

```text
cn-ai-dev-design
  → change-router（类型 = research）
  → project-context（建议薄读）
  → autonomy-contract
  → cn-ai-dev-research
        │
        ├─ promote      →（可选）decision-docs → 再开 iterate
        ├─ no-promote   → 停
        └─ throw-away   → 停（试探码扔掉）
```

方法要点：可证伪问题 → 本地优先证据 → 证据表 → ≥2 选项（含「什么都不做」）→ Adopt/Extend/Compose/Build → 上述三结论之一。

它 **不是** 产品 JTBD / MVP；范围糊了回 `cn-product-*`。也不必等前端/后端定稿齐才开。

---

## Q2：是不是「后置本地代码现状查询」？PRD 之后、开发之前的技术调研，`类型 = research` 是否不适用？

**A：不完全是；PRD 后、开写前的技术调研正是典型 research，路由适用。**

| 澄清 | 结论 |
|------|------|
| 「先本地代码」 | **证据优先级**（代码/测试/Map/契约 → 再博客/外网），不是「只能查现状」 |
| Router 定义 | `Status quo / tech / article feasibility`——现状 recon **与** 技术/文章可行性都算 |
| PRD/handoff 已有 → 开写前 feasibility / spike | ✅ `change-router = research` |
| 「文档和代码对不上」 | ❌ 走 `brownfield-align` |
| 「做不做 / 切哪几刀」 | ❌ 回 `cn-product-*` |

标准串法：

```text
cn-product（handoff 已有）
  → cn-ai-dev-design · research
  → 人明确 promote
  → 再开一轮 iterate（impl-spec → slice → loop → …）
```

中间必须有 **promote 闸**；不要在调研轨里把实现写完。

一句话：**research = 写码前的工程可行性轨**（方法上 local-first），不是「事后查代码」专用，更不是产品 framing。

---

## 负空间

- 不把本笔记升格成 protocol / standing，除非过升格闸 + 人确认。  
- 不进 `docs/MAP.md` beachhead；Research 读集可打开 notes，做事 R0 不灌。  
- 配方细节变更以 `scenarios.md` / 各 SKILL 为准，本页只记澄清结论。
