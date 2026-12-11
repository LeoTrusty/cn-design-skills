# READ-MAP（Changing → Read）

> 仓自有 defensive 表。先定 **change + intent**，再开读集；禁止开场灌全 `protocol_roots` / `docs/intro`。  
> 通用类型表 → `stewards/cn-docs-protocol/references/changing-read.md`。

| change | intent | read (tier) | skip |
|--------|--------|-------------|------|
| 改本仓行为 / 布局边界 | other | `AGENTS.md` (standing) · 触达 `docs/MAP.md` 行 | 全 intro 百科；未触达 pack design |
| 受管 md / 升格 / 预算 / review 根 | other | `stewards/cn-docs-protocol/SKILL.md` · `.steward/docs.toml` · 按需 `references/checkers.md` | 域 `cn-*-design` 定稿环；skillware 产品壳细部 |
| 规范术语 / 命名仲裁（pack·steward·meta·蒸馏等） | other | standing + `docs/protocol/glossary.md`；docs 治理词再开 `surface-terms` | 日常改代码预灌全表；把 intro 当术语真源 |
| 文档↔代码漂移嫌疑 | other | standing + 嫌疑路径 + **代码/机检**；mode=align | 只读旧散文「以文档为准」 |
| 用 skillware 开口 / 跑编排 | consume | standing + `packs/cn-skillware/docs/scenarios.md`（迷路再 `GUIDE` / `architecture`） | pack `docs/design/` · `distill/` · 仓 `docs/intro/**/skillware` 复述 · 全 protocol |
| 改 skillware GUIDE / scenarios / architecture | maintain | standing + `packs/cn-skillware/docs/architecture.md` + 触达页 | 全部 `cn-sw-*` deep-dive；无关定稿全集 |
| 改某一 `cn-sw-*` / `cn-skillware-design` SKILL | edit | 该 `SKILL.md` + 一层 references + 相关归属行 | 整包 `docs/` 旅游；全部 sibling |
| 用 frontend / backend / mobile / agent 开口 | consume | standing + 该包 `docs/GUIDE.md`（有 philosophy 可链） | 该包 `docs/design/` 全集；仓 intro modules 长文；全 protocol |
| 改上述包 GUIDE / philosophy | maintain | standing + 该包 GUIDE + 触达页 | 全部积木 SKILL；无关 design |
| 改包内某一个域 skill | edit | 该 skill + 一层 refs | 整包 docs 旅游 |
| 用 ai-dev 改代码工作流 | consume | standing + `packs/cn-ai-dev/docs/scenarios.md` | 把 ai-dev 当文档百科；灌全 protocol |
| 新 claim / 跨 pack 归属 | other | `meta/OWNERSHIP.md` + 目标 OWNERSHIP.* | 复制长文进多处 |
| 技术要求发散调研 / landscape | other | standing + `stewards/cn-tech-explore/SKILL.md` · `.steward/explore.toml` | 把 `out/` 登 Map；配置写进 `docs.toml`；串 research/docs 流水线；全 protocol |
| 改 explore 清单 / 取数策略 | other | standing + `stewards/cn-tech-explore/references/config-min.md` + 触达清单 md | 升格 LandscapeBrief 进 protocol；学 docs 报 Scaffold gap |
| 工具主类未定（CLI/MCP/skill） | other | standing + `stewards/cn-tool-framing/SKILL.md` | 业务 JTBD；skillware 壳细部；灌全 protocol |
