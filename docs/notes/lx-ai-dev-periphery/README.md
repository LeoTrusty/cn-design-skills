# lx-ai-dev 外围设计笔记（二次开发参考）

> **tier:** unmanaged（笔记 / 二次开发对照；**非** standing / protocol；默认不进做事 R0）  
> **kind:** 设计笔记 · 外围落地对照  
> **用途:** 给要把 `cn-ai-dev` 从「好 packs」推到「能装进真实仓、少人介入改代码」的人：对照第三方开源怎么做、本仓缺口在哪、`./lx-ai-dev` 骨架草案怎么取舍。  
> **不是:** claim 真源、行为边界、可安装产品正文。学到可蒸馏 claim → 走 `cn-skill-distill` 落到归属面。  
> **记录日:** 2026-12-10  
> **输出约定:** 设计路径为仓库旁或本仓相对 `./lx-ai-dev`；**本目录只存笔记，不代替实际脚手架落盘。**

## 一句话

**内核已有；缺的是外围插座。**  
`cn-ai-dev-*` 提供变更路由 → 自治 → 规格 → 切片 → 证据 → ready-for-PR；生产级差距在固定落盘、脚本门禁、阶段命令、试点仓，而不是再堆百科。

## 本目录怎么读

| 文件 | 读什么 |
|------|--------|
| [gap-vs-peers.md](./gap-vs-peers.md) | 五仓第三方机制对照 + cn-ai-dev 缺口表 |
| [scaffold-draft.md](./scaffold-draft.md) | `./lx-ai-dev` 骨架草案、字段取舍、刻意不做 |
| [repo-mock-io.md](./repo-mock-io.md) | **Q:** ai-dev 运行时读写？mock 树谁产谁读？ |
| [docs-protocol-repo-io.md](./docs-protocol-repo-io.md) | **Q:** docs-protocol 目标仓文件结构？改动点有哪些？ |
| [docs-protocol-vs-ai-dev-repo-layout.md](./docs-protocol-vs-ai-dev-repo-layout.md) | **Q:** docs-protocol 与 ai-dev 目标仓目录异同？谁盖章？ |
| [agent-lean-constitution.md](./agent-lean-constitution.md) | 新仓通用 **Lean Constitution** 开场草稿（`AGENTS.md` 瘦模板；非本仓真源） |
| [../lx-ai-dev-constraints/](../lx-ai-dev-constraints/) | 二次开发防偏离合同（INVARIANTS / 归属 / 调用 / 落盘 / Forbidden…） |
| [../ai-programming-skills-sources.md](../ai-programming-skills-sources.md) | 本地克隆路径 + GitHub（翻源码入口） |

## 仓内真源（链，不双写）

| 意图 | 去哪 |
|------|------|
| 落地顺序 P0–P3 | [`packs/cn-ai-dev/docs/landing-roadmap.md`](../../../packs/cn-ai-dev/docs/landing-roadmap.md) |
| 人少介入机制 | [`packs/cn-ai-dev/docs/philosophy.md`](../../../packs/cn-ai-dev/docs/philosophy.md) |
| 证据 / 锚点 / 读写点 | [`docs/design/cn-ai-dev-dev-flow-provenance.md`](../../design/cn-ai-dev-dev-flow-provenance.md) |
| 文档层够不够、写什么 | [`docs/design/cn-docs-protocol-dev-flow-doc-types.md`](../../design/cn-docs-protocol-dev-flow-doc-types.md) |
| 文档 tier / 升格 | `stewards/cn-docs-protocol`（`references/tiers.md` 等） |
| 积木表 | [`packs/cn-ai-dev/README.md`](../../../packs/cn-ai-dev/README.md) |

## 负空间（硬）

- **不**把本目录登进 `docs/MAP.md` beachhead（Research 读集可打开 notes；做事 R0 不灌）。  
- **不**升格成 protocol / standing，除非过升格四条件 + 人闸。  
- **不**在 `cn-ai-dev/skills` 下新增 product / FE / BE 百科积木。  
- **不**默认 auto-ship；停在 ready-for-PR，上生产链 `cn-delivery-*`。  
- 第三方 README **禁止**大段复制进 protocol；蒸馏只取 claim 到归属面。

## 与 docs-protocol 的关系

本笔记落在 `unmanaged_globs`（`**/notes/**`），属文章记忆 / 二次开发对照。  
开发流程文档物种 **够用**（见 doc-types artifact）：缺的是落地四角色 + 写点纪律，不是新 tier。  
二次开发若改受管面：先查 `meta/OWNERSHIP.md` + 目标面 OWNERSHIP；路径闸见 `.steward/docs.toml`。
