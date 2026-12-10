# Validate R2 — cn-sw-config-overlay · 可配置能力模型

Corpus: 本仓会话澄清 + [`docs/notes/bmad-skillware-config-overlay-qa.md`](../../../docs/notes/bmad-skillware-config-overlay-qa.md)；对照 BMAD-METHOD `customize.toml` 族（原料，非权威键名清单）。

**目标面（唯一）：** `packs/cn-skillware` → `cn-sw-config-overlay`  
**允许新建积木：** no  
**平台：** generic（去 BMAD/`_bmad` 专名后仍成立）

## Claims → landing

| ID | Claim | Verdict | Strength | Landing |
|----|-------|---------|----------|---------|
| C1 | 定稿须用 **WHAT 四能力** 声明 overlay 暴露面：A 注入上下文 · B 改执行话术 · C 改资源指针 · D 改可选动作表（按 id 合并） | ACCEPT | 默认 | `cn-sw-config-overlay` SKILL + guide |
| C2 | **生命周期缝（lifecycle seam）** 是 WHEN 轴，**不是**第 5 种 WHAT；缝上载荷仍标 A/B/C/D | ACCEPT | 默认 | 同上 |
| C3 | 定稿须列出 **命名缝**（activation 前后 / stage before·after / on_complete 等）；默认空 = no-op；缝名宜对齐编排阶段边界（DAG 归 orchestration） | ACCEPT | 默认 | SKILL Required output + Related |
| C4 | **双模值**（无前缀=字面；`file:`=读路径/glob）是 A 与缝载荷的默认值形态；可选扩 `skill:` / `tool:`——非每个键都双模 | ACCEPT | 默认 | SKILL + deep-dive |
| C5 | **Config lifecycle seam ≠ host Stop/Write hook**：前者 overlay 可挂行为；后者 runtime-surface / determinism 门禁 | ACCEPT | 默认 | SKILL When NOT / Related + deep-dive |
| C6 | Forbidden 扩一句：缝载荷 **不得**削弱 checker / 伪造 stage 完成 / 关掉硬闸 | ACCEPT | 默认 | SKILL Forbidden/Stress（已有「overlay disables checker」加固） |
| C7 | 命名指南：通用 per-skill `customize.toml`（多键/人设/缝）vs 域内策略文件（如 `sources.toml`）+ 目录覆盖（`templates/`/`rubrics/`）——同属 overlay，形态可并存 | ACCEPT | 默认 | deep-dive + guide（关 TODO） |
| C8 | Required design output 增补：暴露的 WHAT（A–D 勾选）+ 命名缝表 + 各键值形态（scalar / 双模 / 表行） | ACCEPT | 默认 | SKILL Required |
| C9 | 7 条机制原语收成短表（覆盖/合并/双模/锚点/resolve/幸存/禁止），作 A–D+缝 的底座；已有 resolve/三分/Forbidden **不重写合同**，只补缺名（双模、锚点、缝） | ACCEPT | 可选（deep-dive 主放；SKILL 极短链） | deep-dive 为主 |
| C10 | BMAD 菜单/派对/透镜/人设键名清单当 skillware **必做** | REJECT | — | 笔记负空间；不进正文 |
| C11 | 「对齐 BMAD 优先补 A+B」路线图 | REJECT | — | 仅 notes；非兼容承诺 |
| C12 | docs-protocol 路径配置百科 / prompt-in-toml | REJECT | — | 归 `cn-docs-protocol`；本面不蒸 |
| C13 | 身份字段（产品名/角色 title）可 customize | REJECT | — | 已有 Don't；不重复长写 |
| C14 | 把 host hooks 决策收进 config-overlay | REJECT | — | 归 `cn-sw-runtime-surface` |

## Fork test

去掉 BMAD / `_bmad` / `persistent_facts` 等专名后：A–D、WHEN 缝、双模、与 host-hook 切刀、命名二分仍改变「定稿要写什么」→ **generic**。

## Negatives checked

- 不偷 `cn-sw-orchestration` 的阶段 DAG / stage-stop 语义（只要求缝名对齐）  
- 不偷 `cn-sw-runtime-surface` 的 host hooks  
- 不偷 `cn-sw-determinism-boundary` 的 checker≠verifier（只 Forbidden 联指）  
- 不偷 `cn-sw-artifact-truth` 的 layer 3  
- 不把 docs-protocol / 产品 JTBD 蒸进本面  
- 不删既有 Stress / 三分 / earns a setting / resolve 合同块  

## 落地（2026-12-10 · 已执行）

1. ✅ `skills/cn-sw-config-overlay/SKILL.md` — WHAT A–D + WHEN 缝、双模、Required 7–9、Forbidden/Stress/Related/When NOT  
2. ✅ `references/deep-dive.md` — 原语表、双模、seam vs host hook、customize vs 域内文件  
3. ✅ `docs/guide/config-overlay.md` — 能力映射；TODO 关闭；Forbidden 含缝  
4. ✅ `references/providers/generic.md` — 一行点名 WHAT/WHEN  
5. ✅ notes 链到本 validate（仍 unmanaged）  
6. ✅ `cn-skill-evals` iteration-5 scored（pass；mean Δ ≈ +26.7）

## 邻域不回归闸（落地后做）

既有三分、earns a setting、resolve、Forbidden、与 artifact/packaging/host/determinism Related —— **只允许**与 C1–C9 相关的增强；禁止删 Stress/Pivot 类块。
