# cn-skillware · Config Overlay API（能力面）

> **tier:** unmanaged · **kind:** API 摘要（研究读集；**非** SoT）  
> **SoT:** [`cn-sw-config-overlay`](../../packs/cn-skillware/skills/cn-sw-config-overlay/SKILL.md) · [deep-dive](../../packs/cn-skillware/skills/cn-sw-config-overlay/references/deep-dive.md) · [guide](../../packs/cn-skillware/docs/guide/config-overlay.md)  
> **binding 样例:** [`simples/ashare-research` §6](../../simples/ashare-research/docs/usage.md)  
> **对照笔记:** [bmad-skillware-config-overlay-qa.md](./bmad-skillware-config-overlay-qa.md)  
> **date:** 2026-12-10

---

## Interface

```text
ConfigOverlay
  resolve(project) -> EffectiveConfig
  layers: Shipped | InstallState | Overlay | Artifacts
  axes: WhatCapability × WhenPlacement
```

| 方法 / 约束 | 契约 |
|-------------|------|
| `resolve` | **唯一**读入口。Caller（skill）禁止手并 TOML / 私写 overlay。 |
| 兼容承诺 | 每个暴露键 = 稳定 API；undeclared 或 declare-but-ignore = **dead key**（缺陷）。 |
| 零覆盖 | `EffectiveConfig` 在无 overlay 时必须可运行。 |
| 身份字段 | `name` / product role **不在**本 API；变更 → 新 module，非 overlay。 |

### Customizable surface

| Surface | 可自定义 | 不可 |
|---------|----------|------|
| **字段（keys）** | overlay 覆盖/追加产品 `exposes` 已声明的键与值 | 未声明键（dead key）；`Forbidden`；身份字段 |
| **生命周期（seams）** | 往定稿已命名的缝上挂 payload（仍是 A–D） | 私自发明 skill 不消费的缝名；用缝关闸 / 伪造 stage done |

二者均可配，范围 = **已暴露 API 面**，不是任意可改。

---

## Types · Mechanism primitives

| ID | Type | Semantics |
|----|------|-----------|
| P1 | `Override` | Merge order: `shipped ← team ← user`。Scalar: replace. |
| P2 | `ListMerge` | Arrays: append。`[[table]]` with `code`\|`id`: match→replace, else append. |
| P3 | `DualModeValue` | `literal` \| `file:{path\|glob}` \| optional `skill:` \| `tool:`. |
| P4 | `PathAnchor` | `{project-root}` \| `{skill-root}` \| product output keys. |
| P5 | `Resolve` | Single script（或薄 facade 只调它）. |
| P6 | `Survive` | Overlay 路径在 update 覆写树外；setup migrate，不 wipe 已有 team 文件. |
| P7 | `Forbidden` | Overlay / seam payload **不得**关闭硬闸、软通过 checker、伪造 stage done. |

---

## Types · WhatCapability（A–D）

改**哪类**行为。产品 `exposes: WhatCapability[]`；未列出 = 未承诺。

| ID | Name | Input shape | Effect |
|----|------|-------------|--------|
| **A** | `InjectContext` | `DualModeValue[]` 或域策略 TOML | 会话/流水线持有的事实与规矩 |
| **B** | `ChangeTalk` | `string`（短/长） | 步骤消费的追加指令，或整段配方替换 |
| **C** | `RetargetResource` | path / dir overlay | 模板、rubric、策略表、产物相关骨架指针 |
| **D** | `EditActionTable` | `ListMerge` on rows | 按 `code`\|`id` 增换菜单 / 透镜 / 技法行 |

```text
// 推荐最小暴露（v1）
exposes: [A, C]          // 域策略 + 模板/rubric
// 可选
exposes: [A, B, C, D]    // 全开须各自有 resolve 消费点
```

---

## Types · WhenPlacement

改**何时**生效。与 What **正交**。

| ID | Name | Default | Effect |
|----|------|---------|--------|
| W1 | `GlobalOverride` | shipped value | 整键替换 |
| W2 | `LifecycleSeam` | empty → **no-op** | 命名缝上挂载 payload |
| W3 | `TableRowMerge` | shipped rows | 仅 D：按行 id 合并 |

### `LifecycleSeam`（阶段缝）

```text
SeamName = activation_prepend | activation_append
         | {stage}_before | {stage}_after
         | on_complete
         | …

seam(name: SeamName, payload: WhatCapability) -> void
// payload 仍是 A|B|C|D；缝本身不是第 5 种 What
```

| 易混标识符 | Owner API | 职责 |
|------------|-----------|------|
| `LifecycleSeam` | `cn-sw-config-overlay` | 可配置挂载点 |
| Host `Stop`/`Write` hook | `cn-sw-runtime-surface` + determinism | 机械门禁 |
| Stage DAG / stage-stop | `cn-sw-orchestration` | 阶段机；seam 名应对齐，但不拥有 DAG |

---

## Types · Layer

路径字符串可变；**layer id 语义固定**。

| Layer | Mutability on update | Typical path |
|-------|----------------------|--------------|
| `0 Shipped` | overwritten | `skills/` `templates/` `schema/` |
| `1 InstallState` | rebuild + migrate | `_*/config.toml`, synced scripts |
| `2 Overlay` | **must survive** | `_*/custom/**` |
| `3 Artifacts` | **never wipe** | 产物根（`cn-sw-artifact-truth`） |

---

## Types · OverlayShape（layer 2 载体）

| Shape | When | Schema sketch |
|-------|------|---------------|
| `CustomizeToml` | 多键 / DualMode / Seam / D | per-skill toml + team/user twins |
| `DomainPolicyToml` | 少键、checker 直读 | e.g. `sources.toml`, `policy.toml` |
| `DirOverlay` | 文件资源 | `templates/`, `rubrics/` |

`DualModeValue` 默认作用于 **A** 与多数 **Seam payload**。  
不适用：纯 path、enum、整段 `B` GlobalOverride、`DirOverlay`。

---

## Errors · Forbidden

| Code | Condition |
|------|-----------|
| `FORBIDDEN_DISABLE_GATE` | overlay/seam 关闭 blacklist / require-high / 等价硬闸 |
| `FORBIDDEN_SOFT_PASS` | checker 改「仅警告仍标 done」 |
| `FORBIDDEN_FAKE_STAGE` | seam 伪造 stage 完成 |
| `FORBIDDEN_OVERLAY_IN_SHIPPED` | custom 指回会被 update 覆盖的出厂树 |
| `FORBIDDEN_WIPE_L2_L3` | setup `rm -rf` custom 或产物根 |
| `DEAD_KEY` | 键已 declare，resolve/skill 未消费 |

---

## Required response（定稿 / 设计输出）

实现或定稿须返回：

```text
{
  layers: PathTable,           // L0–L3；L3 显式归属 artifact-truth
  resolve: CommandRef,         // 唯一 resolve
  survive: MigrateTable,       // rename / first-create
  forbidden: Forbidden[],      // 含 seam
  setup_writer: CommandRef,    // 写 L1、migrate L2
  exposes_what: WhatCapability[],
  seams: SeamName[] | [],      // [] = v1 无缝（显式）
  keys: [{ name, shape: scalar|dual|table_row, when }]
}
```

Post-update：**必须**跑 product setup → rebuild L1 · migrate L2 · touch≠L3。

---

## Binding · ashare-research（reference implementation）

| Path under `_research/custom/` | What | Notes |
|--------------------------------|------|-------|
| `sources.toml` | A | domain policy |
| `policy.toml` | A + Forbidden | soft limits only |
| `templates/*` | C | DirOverlay |
| `rubrics/*` | C | DirOverlay |
| seams / D | — | **not exposed** |

---

## Out of scope

| 排除 | 归属 |
|------|------|
| BMAD menu / party / persona 键清单作必做集 | 非本 API |
| docs 路径 / budget 配置 | `cn-docs-protocol` · `config-min` |
| 本文件升格 standing/protocol | 需显式 promote；SoT 在 pack |
| 本页与 SoT 冲突 | **以 SoT 为准**；修 pack 或删本页复述 |
