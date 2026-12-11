# Stewards（家族治理面）

[English](../en/stewards.md) · [中文索引](./README.md)

开工工具形态还没定、仓里受管文档越写越乱、或技术要求要先多源摸 landscape——这些**不是**某个业务域 pack 的事。  
`stewards/` 与 `packs/` **平级**：可蒸馏、**不能**当域插件单独安装。管工具开工切刀、受管 docs 政策、技术发散调研——**不是**业务 JTBD，也**不是** skill 产品壳定稿。

> **对外真源在 `stewards/`。** 仓级 intro 只写背景与边界；细则不复述 `SKILL.md` / `references/`。人读展开 → [modules/tool-framing](./modules/tool-framing/) · [modules/docs-protocol](./modules/docs-protocol/) · [modules/tech-explore](./modules/tech-explore/)。

## 现有面

| Steward | 管什么 | 人读介绍 | 入口 | 轻开口 |
|---------|--------|----------|------|--------|
| [cn-tool-framing](../../../stewards/cn-tool-framing/) | 工具主类（CLI / MCP / skill / companion…）→ MVP/OOS → handoff | [modules/tool-framing](./modules/tool-framing/) | [`SKILL.md`](../../../stewards/cn-tool-framing/SKILL.md) | [scenarios](../../../stewards/cn-tool-framing/docs/scenarios.md) |
| [cn-docs-protocol](../../../stewards/cn-docs-protocol/) | 受管 md 分层 / 升格 / 预算；`.steward` 路径闸 | [modules/docs-protocol](./modules/docs-protocol/) | [`SKILL.md`](../../../stewards/cn-docs-protocol/SKILL.md) | [scenarios](../../../stewards/cn-docs-protocol/docs/scenarios.md) |
| [cn-tech-explore](../../../stewards/cn-tech-explore/) | 技术要求多源发散 → LandscapeBrief 落 `.steward/explore/out` 即停 | [modules/tech-explore](./modules/tech-explore/) | [`SKILL.md`](../../../stewards/cn-tech-explore/SKILL.md) | [scenarios](../../../stewards/cn-tech-explore/docs/scenarios.md) |

目录总表 → [`stewards/README.md`](../../../stewards/README.md)。本仓路径闸 → [`.steward/docs.toml`](../../../.steward/docs.toml) · [`.steward/explore.toml`](../../../.steward/explore.toml)。触达索引 → [`docs/MAP.md`](../../MAP.md)。

## 怎么选（相对 packs）

```text
业务 App / 市场机会 / JTBD？     → cn-product（pack），不要走 steward
工具主类还没定（CLI vs MCP…）？ → cn-tool-framing
已定「做 skill 壳」？            → cn-skillware（pack）；可先经 tool-framing
改代码实现环 / 自治续跑？       → cn-ai-dev（pack）；docs 政策不蒸进其正文
受管 md / 升格 / 预算 / review？ → cn-docs-protocol
技术要求先摸选项图 / landscape？ → cn-tech-explore（停在 Brief；不写码）
```

## 边界

| 是 | 不是 |
|----|------|
| 家族级治理 / framing skill | 可安装域 pack |
| `stewards/cn-<purpose>/` 命名 | `cn-*-design` 触发词抢域定稿 |
| 蒸馏落地 `references/` | 把全仓 README 写成百科 |
| Product steward | **未建** → 勿假装已有 |

维护入口见 [维护者](./maintainers.md)；加深正文用 `cn-skill-distill`。
