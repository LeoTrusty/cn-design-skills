`cn-docs-protocol` 管的是**目标仓文档治理骨架与升格闸**，不写实现环。对 repo 的改动面可以分成「scaffold 必落」和「后续模式才动」。

## 目标仓文件结构（默认键）

```text

<repo>/

├── .steward/docs.toml              ★ scaffold 必写（路径闸真源）

├── [AGENTS.md](http://AGENTS.md)                       ★ scaffold 瘦 standing；之后 promote/optimize/写点C

├── [STATUS.md](http://STATUS.md)                       ★ scaffold 空表头；写点 B / align

├── docs/

│   ├── [MAP.md](http://MAP.md)                      ★ scaffold 空骨架；写点 A / align / promote 补锚点行

│   ├── protocol/                   ★ P0 目录（候选区 ≠ 已升格）

│   │   ├── [READ-MAP.md](http://READ-MAP.md)             ★ scaffold 空壳

│   │   └── [glossary.md](http://glossary.md)             ◇ 非 P0；缺 ≠ gap

│   ├── review/                     ★ P0 空目录（正文不由本 steward 写）

│   ├── design/                     ★ P0 空目录 = artifact_root

│   ├── generated/                  ★ P0 空目录；内容 CI 再生，禁手改

│   └── adr/                        ◇ 配了 decision_root 才有；缺 ≠ gap

└── notes/ · distill/ · CHAT*       ○ unmanaged；可存在，本面不强制创建

```

机检 `check_scaffold_p0.py`：缺 toml / standing / MAP / STATUS / READ-MAP / 上述四类目录 → **不得标 scaffold done**。

---

## 对 repo 的改动点

| 模式 / 动作 | 会改仓里什么 | 默认不改 / 只提案 |

|-------------|--------------|-------------------|

| **scaffold** | toml、瘦 AGENTS、空 MAP/STATUS、空 READ-MAP、protocol/review/design/generated 目录 | 不写架构百科、protocol 正文、glossary、ADR、generated 内容 |

| **ingest** | 人批准后写入获准 home | 默认 unmanaged；目录在 ≠ 已升格 |

| **promote** | 已证边界进 protocol/standing；Map 只补真锚点 | 愿望/口头约定不升格；要人闸 |

| **align** | 触达 standing/protocol/index；generated 重跑；Status 记分歧 | 不手改 generated；不顺手改未触达旅程 |

| **optimize** | relocate / condense / demote（变少） | 不以「覆盖率」扩写 |

| **classify-only** | 无落盘 | 只出 ledger + tier |

| **写点 A**（ai-dev 消费路径） | 触达 Map 行 | ≠ promote |

| **写点 B** | Status；有 `decision_root` 则 ADR | ≠ 实现游记升 protocol |

| **写点 C** | Constitution 短条提案 | 同回合不灌 runbook/架构进 standing |

升格/降级 **protocol·standing** 只走本 steward`cn-ai-dev` 只消费 resolved 路径与 Changing→Read，**不拥有**治理正文。

---


## 配置改动点`.steward/docs.toml`）

二次开发常改的键`review_rootdecision_rootresearch_globsstanding_paths`（如加 `CONSTRAINTS.md`）`artifact_root`。  

缺 glossary / ADR 树 / 空 `research_globs` **都不是** Scaffold gap`promote_requires_human` 默认 `true`，禁止静默关预算检查。