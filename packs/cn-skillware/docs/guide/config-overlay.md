# 可配置 · Config overlay

> 合同细节：`cn-sw-config-overlay`；落地样例：`simples/ashare-research`。

## 为什么要三分

团队要改行为，但不能 fork 整包；升级不能抹掉名单与产物。

| 层 | 典型路径 | 升级 |
|----|----------|------|
| 0 出厂 | 包内 `skills/` `templates/` `schema/` | 可被 overwrite |
| 1 安装态 | `_research/config.toml`、本地 `scripts/`、`schema/` 副本 | 可重建 + migrate |
| 2 overlay | `_research/custom/*` | **必须幸存** |
| 3 产物 | `.research/<ticker>/` 或项目约定产物根 | **永不 wipe** |

路径名因产品而异（`_research` / `_runtime` / `.pipe`…），**分层语义不变**。

## 先选能力，再列文件

定稿先勾 **WHAT**（改哪类行为）和 **WHEN**（何时生效），再映射到具体键/文件：

| WHAT | 含义 | ashare 样例 |
|------|------|-------------|
| **A** 注入上下文 | 团队规矩 / 策略事实 | `custom/sources.toml`、`policy.toml` |
| **B** 改执行话术 | 某步追加或整段替换指令 | （样例未默认暴露；可用生命周期缝） |
| **C** 改资源指针 | 模板、rubric、产物相关骨架 | `custom/templates/`、`custom/rubrics/` |
| **D** 改可选动作表 | 按 id 增换菜单/透镜/技法行 | （样例未默认暴露） |

| WHEN | 含义 |
|------|------|
| 全局覆盖 | 直接替换出厂标量/配方 |
| **生命周期缝** | 命名空槽（activation / stage before·after / on_complete）；默认空 = 不做事 |
| 表行合并 | D：按 `code`/`id` 替换或追加 |

**缝 ≠ 宿主 Stop/Write hook**（后者是运行时门禁，归 runtime-surface / determinism）。  
缝上挂的仍是 A/B/C/D，不是第五种能力。

Merge：shipped ← team ← user；标量替换；数组追加；带 `code`/`id` 的表按键合并。  
Skills **只读** `resolve-config`（或等价）输出；禁止手并 TOML、禁止 skill 改写 custom。

## 形态：customize.toml vs 域内文件

同属 layer 2（升级幸存），形态可并存：

| 形态 | 何时 | 例 |
|------|------|----|
| per-skill `customize.toml`（+ team/user 孪生） | 多键、双模事实、生命周期缝、动作表 | 通用 skill 壳 |
| 域内策略 TOML | 少量稳定策略键、常被 checker 消费 | `sources.toml`、`policy.toml` |
| 目录覆盖 | 文件型资源 | `templates/`、`rubrics/` |

双模值（A / 多数缝载荷）：无前缀 = 字面；`file:` = 读路径/glob；可选 `skill:` / `tool:`。  
纯路径、枚举、整段配方替换、目录覆盖——不必强行双模。

## 团队通常自定义什么（ashare）

| 类别 | 示例键/文件 | WHAT |
|------|-------------|------|
| 源策略 / 策略表 | `custom/sources.toml` | A |
| 软偏好 | `custom/policy.toml` | A（软）+ Forbidden |
| 模板 | `custom/templates/` | C |
| 审阅合同 | `custom/rubrics/` | C |
| 可选 | `universe.toml`、凭证指针 | C；默认关；见 [advanced.md](./advanced.md) |

## Forbidden（兼容红线）

- 用 overlay **或缝载荷**关闭 blacklist / require-high（或项目等价硬闸）
- 把 checker 改成「软通过 / 仅警告仍标 done」；缝上伪造 stage 完成
- 把 custom 指回会被 update 覆盖的出厂树
- setup 里 `rm -rf` custom 或产物根

## Setup 合同

内容更新（`skills update` / 插件升级）后 **必须**跑产品 setup（如 `/research-setup`）：

1. 可重建 layer1  
2. migrate layer2（缺文件补齐，**不覆盖**已有团队文件）  
3. 不碰 layer3  

## 最小检查清单

- [ ] 定稿里写清四层路径表
- [ ] 勾选暴露的 WHAT（A–D）与命名缝（或写明 v1 无缝）
- [ ] 列出可覆写键 = 兼容承诺（含值形态：标量 / 双模 / 表行）
- [ ] Forbidden 进 Tier1（含缝）
- [ ] 冒烟：改 custom → 再 setup → 标记仍在；产物仍在

## 样例

- 设计定稿：`docs/design/a-share-individual-research.md` §7 / §9  
- 实现：`simples/ashare-research/docs/usage.md` §6 可自定义文件列表  
