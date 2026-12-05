# Design skill contract

每个 **building-block** skill 遵循本契约。Orchestrator（`cn-*-design`）豁免积木表格式，只负责方法与路由。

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
