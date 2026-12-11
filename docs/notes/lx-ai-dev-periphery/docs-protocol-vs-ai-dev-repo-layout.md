# cn-docs-protocol vs cn-ai-dev · 目标仓目录异同

> **tier:** unmanaged · 本目录附属  
> **记录日:** 2026-12-12  
> **用途:** Q→A 笔记：问题见下节；正文是结论对照。  
> **不是:** claim 真源；路径细节以各 skill / steward 正文为准。  
> **姊妹笔记:** [repo-mock-io.md](./repo-mock-io.md)（ai-dev 谁产谁读）· [docs-protocol-repo-io.md](./docs-protocol-repo-io.md)（docs-protocol 落盘与改动点）

## 问题

1. **`cn-docs-protocol` 与 `cn-ai-dev` 对应 repo 的目录文件结构，有哪些相同点？**  
2. **有哪些不同点？**  
3. **并置到同一棵目标仓树上，各自盖章哪些路径？**

## 答案（摘要）

共享「瘦壳四件套」路径；docs-protocol 多出**治理骨架与机检目录**；ai-dev 多出**实现环产物与业务码**。  
前者定路径与升格闸，后者在路径上读写改代码。  
写点 A/B/C 两边对齐，且 **≠** promote protocol。

---

## 答 1 · 同（重叠路径）

| 路径 | docs-protocol | cn-ai-dev |
|------|---------------|-----------|
| `AGENTS.md` | scaffold 瘦 standing | bootstrap / project-context / 写点 C |
| `STATUS.md` | scaffold 空表头；align | 写点 B / project-context |
| `docs/MAP.md` | scaffold 空骨架；promote/align | bootstrap / 写点 A / align |
| `docs/design/` | P0 **空目录**（artifact_root） | design **写入** settled 定稿 |
| `docs/adr/`（或 `doc/adr`） | 可选 `decision_root`，缺 ≠ gap | decision-docs / bootstrap 可选空桩 |
| `CONSTRAINTS.md` | 可进 `standing_paths`，非默认必有 | bootstrap / project-context 常写 |

写点交接一致：

| 写点 | 允许动 | **不等于** |
|------|--------|------------|
| **A** | 触达 Map 行/锚点 | promote / demote `protocol`·`standing` |
| **B** | Status；有则 ADR | 实现游记升格进 protocol |
| **C** | Constitution 短条提案 | 同回合灌 architecture/runbook 进 standing |
| **Align** | 漂移表 → 触达 index | 散文盖红测；顺手升格未证边界 |

---

## 答 2 · 异（各管一块）

| | **仅 / 主属 docs-protocol** | **仅 / 主属 cn-ai-dev** |
|--|------------------------------|-------------------------|
| 配置闸 | `.steward/docs.toml`（必有才算 scaffold） | 无对等文件；读 resolved 路径 |
| Changing→Read | `docs/protocol/READ-MAP.md` | 消费，不拥有 |
| 协议候选区 | `docs/protocol/`（目录 ≠ 已升格） | 不写治理正文 |
| 审阅根 | `docs/review/`（P0 空目录） | 审阅结论形状；不建该目录合同 |
| 生成物根 | `docs/generated/`（禁手改） | 不拥有 |
| 术语 | `glossary.md` 等（非 P0） | 不写 |
| unmanaged | `notes/` · `distill/` · `CHAT*` 声明不管 | 不定义这套 glob |
| 业务实现 | **不写** | `src/` · `tests/` · 分支 commit |
| 契约 SoT | 只当锚点/真源阶梯 | impl-loop 可改（write-set 内） |
| 本轮规格 | 不钉 `impl-spec.md` 等 | 形状 → `docs/design/` Heading；外围可 `.lx/` |
| 多仓 overlay | 不规定 | 可选 `MAP.local.md` |
| 机检 | `check_scaffold_p0` 强制目录/文件存在 | 无 P0 目录机检；靠 recipe 读写点 |

---

## 答 3 · 并置一棵树（谁盖章）

```text
<repo>/
├── .steward/docs.toml          ← 只 docs-protocol（路径闸）
├── AGENTS.md / STATUS.md       ← 两边都碰（治理壳 vs 实现写点）
├── CONSTRAINTS.md              ← 主 ai-dev；docs-protocol 可选 standing
├── docs/
│   ├── MAP.md [+ MAP.local]    ← 两边都碰；local 主 ai-dev
│   ├── protocol/ · READ-MAP    ← 只 docs-protocol
│   ├── review/ · generated/    ← 只 docs-protocol（P0 空目录）
│   ├── design/                 ← 目录：protocol；正文：ai-dev design
│   └── adr/                    ← 路径：protocol 可选配；正文：ai-dev decision-docs
├── src/ · tests/ · openapi/…   ← 只 ai-dev
└── .lx/<change>/…              ← 外围草案，两边都不是 skill 真源
```

**关系：** docs-protocol **先/并行**搭可配置骨架；ai-dev **消费**这些路径做改代码环。  
升格 `protocol`/`standing` 只走 docs-protocol；改业务行为只走 ai-dev。

---

## 负空间

- 本笔记 **不**把重叠路径说成双写真源：壳由 protocol 定层，实现环按写点触达回写。  
- **不**把 `.lx/` 或分文件 `impl-spec.md` 说成已进 pack/steward 合同。  
- **不**用写点 A/B/C 代替 promote/demote。
