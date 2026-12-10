# Skillware Config Overlay API

> **Status:** stable contract (design)  
> **Surface:** `cn-sw-config-overlay`  
> **Consumers:** skillware products, install/setup, resolve clients (agents/scripts)  
> **Reference implementation:** `simples/ashare-research`  
> **Spec home:** [`packs/cn-skillware/skills/cn-sw-config-overlay/SKILL.md`](../../packs/cn-skillware/skills/cn-sw-config-overlay/SKILL.md)

团队在不 fork 出厂包的前提下改行为。每个暴露键是 **兼容承诺**：一旦发布，后续版本须继续识别。

---

## 1. Scope

| In | Out |
|----|-----|
| Overlay 键、合并、resolve、生命周期缝、值形态 | 工作产物目录（artifact layer） |
| 安装态路径与 setup migrate | 宿主 Stop/Write 运行时钩子 |
| Forbidden（不可软关的闸） | 阶段 DAG / stage-stop 语义 |

路径字面量因产品而异（`_runtime` / `_research` / …）；**分层与语义**是本 API 的稳定部分。

---

## 2. Layers

| Layer | ID | Writable by | On product update |
|-------|-----|-------------|-------------------|
| 0 | `shipped` | 发布方 | 可整体覆盖 |
| 1 | `install-state` | setup | 可重建；须 migrate 用户答案 |
| 2 | `overlay` | 团队 / 个人 | **必须幸存** |
| 3 | `artifacts` | 运行产物写者 | **禁止 wipe** |

**Client rule:** 只消费 **resolve** 的输出；禁止手并多层 TOML，禁止 skill 私写 overlay（documented first-run 除外）。

**Merge order:** `shipped → team overlay → user overlay`.

| Value kind | Merge |
|------------|--------|
| scalar | replace |
| array | append |
| array-of-tables with `code` / `id` | match → replace；else append |

---

## 3. Capability surface

配置变更落在两轴上声明；产品定稿须显式勾选。

### 3.1 WHAT — 可改行为类

| Code | Name | Effect | Typical carriers |
|------|------|--------|------------------|
| **A** | `inject_context` | 注入会话/运行期事实与规矩 | 双模列表；域策略 TOML |
| **B** | `change_talk` | 追加或替换步骤所消费的指令 | 字符串标量；缝载荷 |
| **C** | `retarget_resources` | 改模板、策略表、骨架、相关根路径 | 路径键；目录 overlay |
| **D** | `edit_action_tables` | 按稳定 id 增换可选动作行 | `[[table]]` + `code`/`id` |

产品可不实现全集。最小常见集：`A`（域策略）+ `C`（templates / rubrics）。

### 3.2 WHEN — 生效位置

| Code | Name | Semantics |
|------|------|-----------|
| `global` | 全局覆盖 | 替换出厂标量或整段配方 |
| `seam` | 生命周期缝 | 命名空槽；默认空 = no-op |
| `row` | 表行合并 | 仅 **D**；按 `code`/`id` |

**`seam` 不是第五种 WHAT。** 缝上的 payload 仍标注为 A/B/C/D（通常为 B）。

**命名隔离：**

| Term | API owner | Role |
|------|-----------|------|
| `lifecycle_seam` | 本 surface | 配置时可挂的行为缝 |
| host Stop/Write hook | `cn-sw-runtime-surface` | 机械否决门禁 |
| stage DAG | `cn-sw-orchestration` | 阶段机；缝名宜对齐阶段 id，但不拥有 DAG |

建议缝名：`activation_before` / `activation_after`、`<stage>_before` / `<stage>_after`、`on_complete`。

---

## 4. Value shapes

逐键声明；声明后 resolve / 运行时必须分支，否则视为 **dead key**（缺陷）。

| Shape | Wire form | Notes |
|-------|-----------|--------|
| `scalar` | string / number / bool / path / enum | 路径与枚举默认用此形 |
| `dual_mode` | 见下表 | **A** 与多数 **seam** payload 的默认形 |
| `table_row` | array of tables | **D**；须含 `code` 或 `id` |
| `dir_overlay` | 目录树 | templates / rubrics；按查找序覆盖出厂 |

### 4.1 `dual_mode`

| Prefix | Meaning |
|--------|---------|
| *(none)* | 字面事实或指令 |
| `file:` | 路径或 glob；加载内容作为值 |
| `skill:` | 可选；调用已安装 skill（可带参数） |
| `tool:` | 可选；点名外部工具及使用条件 |

锚点（在字符串值内解析）：`{project-root}`、`{skill-root}`、产品级 output 键。

---

## 5. Wire formats（layer 2）

同属 `overlay`，可并存：

| Format | When to expose | Example |
|--------|----------------|---------|
| Per-skill `customize.toml` (+ `.user.toml`) | 多键、缝、双模、动作表 | 通用 skill 壳 |
| Domain policy TOML | 少量稳定策略；常被 checker 消费 | `custom/sources.toml` |
| Directory overlay | 文件型资源 | `custom/templates/` |

Setup 合同：update 后必须跑产品 setup——重建 layer 1、migrate layer 2（补缺、不覆盖已有团队文件）、不碰 layer 3。

---

## 6. Resolve

```text
resolve(project_root, skill | product) → effective_config
```

| Guarantee | |
|-----------|--|
| 单一入口 | 一个 resolve（或薄封装，对外仍一份结果） |
| 零覆盖可跑 | 无 overlay 时 defaults 有效 |
| 无死键 | customize 已声明的键须被消费方读取 |

调用方可选提供 **invoke-time overlay**（等价于一次性 `--set`）；不写入 layer 2。

---

## 7. Errors / Forbidden

下列覆盖 **无效**（须被设计拒绝或 Tier1 测试拦住）：

| Code | Violation |
|------|-----------|
| `forbid.gate_disable` | 用 overlay 或 seam payload 关闭硬闸 / 把 checker 改成软通过 |
| `forbid.fake_stage_done` | 缝上宣称 stage 完成而绕过 checker exit |
| `forbid.overlay_in_shipped_tree` | custom 指回会被 update 覆盖的出厂树 |
| `forbid.wipe_custom_or_artifacts` | setup `rm -rf` layer 2 或 layer 3 |
| `forbid.identity_as_customize` | 产品名 / 角色 title 等身份字段当作可配置键 |
| `forbid.dead_key` | 声明双模或缝但运行时不解析前缀 / 不插入缝 |

---

## 8. Product publish checklist

发布可配置面时，文档与实现须同时给出：

1. Layer 0–3 路径表  
2. `resolve` 命令或 skill 名 + merge 规则  
3. Survive / setup migrate 表  
4. Forbidden 列表（含 seam）  
5. 暴露的 WHAT：`A|B|C|D` 子集  
6. 命名 `seam` 表，或显式 `seams: []`  
7. 每键 `shape`: `scalar | dual_mode | table_row | dir_overlay`  

---

## 9. Reference mapping（ashare）

| API | ashare exposure |
|-----|-----------------|
| Layer 2 | `_research/custom/` |
| **A** | `sources.toml`, `policy.toml` |
| **C** | `templates/`, `rubrics/` |
| **B** / seams | 未默认暴露 |
| **D** | 未默认暴露 |
| resolve | `scripts/resolve_config.py` |

指南与文件级清单：[`docs/guide/config-overlay.md`](../../packs/cn-skillware/docs/guide/config-overlay.md) · [`usage.md` §6](../../simples/ashare-research/docs/usage.md)。
