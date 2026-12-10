# AGENTS.md（本仓宪法 · 瘦）

改本仓行为前先读此文件。长文理念 / 安装 / 卖点 → 根 [README.md](./README.md) 与 `docs/intro/`。真源冲突时：**代码与 `meta/` 合同优先于散文**。

**读下一层：** 触达索引 → [`docs/MAP.md`](./docs/MAP.md)；改动类型 → [`docs/protocol/READ-MAP.md`](./docs/protocol/READ-MAP.md)；路径闸 → [`.steward/docs.toml`](./.steward/docs.toml)。用可安装 pack（如 skillware）→ 该包 **GUIDE / scenarios**，勿灌仓 `docs/protocol`。Docs 机检：`python3 stewards/cn-docs-protocol/scripts/check_scaffold_p0.py`。  
**术语冲突** → [`docs/protocol/glossary.md`](./docs/protocol/glossary.md)（禁在此贴全表）。

## 布局（只记边界）

| 路径 | 是什么 | 不是 |
|------|--------|------|
| `packs/cn-*` | 可安装域插件 | steward / meta 维护协议 |
| `stewards/cn-*` | 家族治理面（可蒸馏、非 pack） | 业务 JTBD；skill 产品壳 |
| `meta/` | 家族契约 + distill / evals / design-doc-review | 域定稿正文 |
| `docs/intro/{zh,en}/` | 给人看的仓级介绍（双语） | claim 归属真源；pack 对外面 |
| `.steward/` | docs 路径闸（`docs.toml`）；explore 配置（`explore.toml` + `explore/`） | 用户介绍 |
| `hosts/` | 宿主薄入口 | 积木深写 |

现有 steward：`cn-tool-framing`（工具 framing）、`cn-docs-protocol`（受管 docs / 路径配置）、`cn-tech-explore`（技术发散调研 → `.steward/explore/out`）。Product steward **未建** → 勿假装已有、勿发明平行面。

## 硬规矩

1. **命名：** 目录名 = skill frontmatter `name` = 全局 ID，**一律 `cn-` 开头**。细节 → [`meta/NAMING.md`](./meta/NAMING.md)。
2. **一事实一归属：** 新 claim 先查 [`meta/OWNERSHIP.md`](./meta/OWNERSHIP.md) + 目标 `OWNERSHIP.pack.md` / `OWNERSHIP.surface.md`；跨 pack **链接**，不复制长文。
3. **工具 vs 业务 vs docs：** CLI / MCP / companion skill / DevTool 切刀 → `cn-tool-framing`；**禁止**蒸进 `cn-product-*`。业务 JTBD → `cn-product`。Skill **壳**细部 → `cn-skillware` / `cn-sw-*`。受管 md / 预算 / review 根 → `cn-docs-protocol`；**禁止**蒸进 `cn-ai-dev` 正文当百科。
4. **勿混淆：** `cn-skill-distill` / `cn-skill-evals`（meta）≠ `cn-skillware` / `cn-sw-*`（pack）。
5. **Steward 目录：** 必须 `stewards/cn-<purpose>/`；不套全量 DESIGN-CONTRACT / REASONING-LOOP。
6. **蒸馏落地：** ACCEPT → 目标面 `references/`（或 SKILL 编排闸）；过程稿只进该面 `docs/distill/`。协议 → [`meta/skill-distill`](./meta/skill-distill/SKILL.md)。
7. **落地后评测：** 更新 evals + with/baseline → [`meta/skill-evals`](./meta/skill-evals/SKILL.md)；目标不明则停问，禁止猜。
8. **跨 pack 依赖：** 只引用裸 skill 名；禁止相对路径依赖其他 pack。
9. **Git：** 未明确要求则不 commit / 不 push。

## 默认下一步

| 意图 | 去哪 |
|------|------|
| 加深 pack / steward 正文 | `cn-skill-distill` |
| 蒸馏后打分 | `cn-skill-evals` |
| 定稿合同回归 | `cn-design-doc-review` |
| 工具主类未定 | `cn-tool-framing` |
| 受管 docs / 路径配置 / ingest | `cn-docs-protocol` |
| 技术要求发散调研 / landscape | `cn-tech-explore` |
| 域架构定稿 | 对应 `cn-*-design` |
