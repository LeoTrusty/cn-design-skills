# 可配置 · Config overlay

> 骨架文档。合同细节：`cn-sw-config-overlay`；落地样例：`simples/ashare-research`。

## 为什么要三分

团队要改行为，但不能 fork 整包；升级不能抹掉名单与产物。

| 层 | 典型路径 | 升级 |
|----|----------|------|
| 0 出厂 | 包内 `skills/` `templates/` `schema/` | 可被 overwrite |
| 1 安装态 | `_research/config.toml`、本地 `scripts/`、`schema/` 副本 | 可重建 + migrate |
| 2 overlay | `_research/custom/*` | **必须幸存** |
| 3 产物 | `.research/<ticker>/` 或项目约定产物根 | **永不 wipe** |

路径名因产品而异（`_research` / `_runtime` / `.pipe`…），**分层语义不变**。

## 团队通常自定义什么

| 类别 | 示例键/文件 | 说明 |
|------|-------------|------|
| 源策略 / 策略表 | `custom/sources.toml` | 黑名单、优先级 |
| 软偏好 | `custom/policy.toml` | 条数、语言；**禁关硬闸** |
| 模板 | `custom/templates/` | 覆盖出厂骨架 |
| 审阅合同 | `custom/rubrics/` | verifier 材料 |
| 可选 | `universe.toml`、凭证指针 | 默认关；见 [advanced.md](./advanced.md) |

Skills **只读** `resolve-config`（或等价）输出；禁止手并 TOML、禁止 skill 改写 custom。

## Forbidden（兼容红线）

- 用 overlay 关闭 blacklist / require-high（或项目等价硬闸）
- 把 checker 改成「软通过 / 仅警告仍标 done」
- 把 custom 指回会被 update 覆盖的出厂树
- setup 里 `rm -rf` custom 或产物根

## Setup 合同

内容更新（`skills update` / 插件升级）后 **必须**跑产品 setup（如 `/research-setup`）：

1. 可重建 layer1  
2. migrate layer2（缺文件补齐，**不覆盖**已有团队文件）  
3. 不碰 layer3  

## 最小检查清单

- [ ] 定稿里写清四层路径表
- [ ] 列出可覆写键 = 兼容承诺
- [ ] Forbidden 进 Tier1
- [ ] 冒烟：改 custom → 再 setup → 标记仍在；产物仍在

## 样例

- 设计定稿：`docs/design/a-share-individual-research.md` §7 / §9  
- 实现：`simples/ashare-research/docs/usage.md` §6 可自定义文件列表  

## TODO（骨架待补）

- [ ] 通用 `customize.toml` vs 域内 `sources.toml` 命名指南
- [ ] merge 顺序伪代码（shipped ← team ← user）
