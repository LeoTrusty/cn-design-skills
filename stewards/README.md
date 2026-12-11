# stewards/

家族级、可蒸馏、**非 pack** 的仓库/工具治理面。与 `packs/` 平级；服务任意 AI coding 仓与工具开工，不只本仓域插件。

仓级介绍（双语；无双写长文）：总览 [zh/stewards.md](../docs/intro/zh/stewards.md) · [en/stewards.md](../docs/intro/en/stewards.md)；人读模块 [tool-framing](../docs/intro/zh/modules/tool-framing/) · [docs-protocol](../docs/intro/zh/modules/docs-protocol/) · [tech-explore](../docs/intro/zh/modules/tech-explore/)

| 类 | 目录 | Skill id | 管什么 |
|----|------|----------|--------|
| Framing | `cn-tool-framing/` | `cn-tool-framing` | 工具主类（CLI/skill/MCP…）→ MVP/OOS → handoff |
| Policy | `cn-docs-protocol/` | `cn-docs-protocol` | 受管 md 分层/升格/预算；最小路径配置（含 review 根） |
| Explore | `cn-tech-explore/` | `cn-tech-explore` | 技术要求发散调研 → LandscapeBrief 落 `.steward/explore/out` |

**不是：** 可安装域插件；业务 JTBD（`cn-product`）；skill 产品壳定稿（`cn-skillware`）。

目录名 = frontmatter `name`，**一律 `cn-` 前缀**（见 `meta/NAMING.md`）。需要新面时建 `stewards/cn-<purpose>/`。

蒸馏：`meta/skill-distill` landing → `stewards/cn-<purpose>/references/`。  
合同：进 `meta/NAMING.md` / `meta/OWNERSHIP.md`；**不**套 DESIGN-CONTRACT / 全量 REASONING-LOOP。
