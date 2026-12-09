# 最小路径配置（目标仓）

Skill **只读一份 resolve 结果**；缺文件则用下表默认——但 **空 `.steward/` / 缺 toml 必须报 Scaffold gap**，不得静默当成「已 scaffold」。机检：`scripts/resolve_docs_config.py` · `check_scaffold_p0.py`。

每个键是 **兼容承诺**（须同时：跨仓会变、是 skill **消费的输入**、藏起来会逼 fork）。布尔功能开关默认 **不加**。

## 必配（最小集 · 默认）

| 键 | 含义 | 默认例 |
|----|------|--------|
| `standing_paths` | 每会话站立（可多文件） | `["AGENTS.md"]` |
| `protocol_roots` | 受管协议面根（候选区，**≠**自动升格） | `["docs/protocol"]` |
| `review_root` | 审阅规则/产物根（二次开发常改） | `"docs/review"` |
| `index.map` | Map | `docs/MAP.md` |
| `index.status` | Status | `STATUS.md` |
| `artifact_root` | 定稿/阶段产物 | `docs/design` |
| `generated_root` | 生成物（禁手改） | `docs/generated` |
| `unmanaged_globs` | 明确不管 | `["**/notes/**","**/distill/**","**/CHAT*"]`；家族仓常加 `docs/intro/**` |

`standing_paths`：**数组**即可多站立文件（如 `AGENTS.md` + `CONSTRAINTS.md`）。拆分条件见 `progressive-disclosure`；**不是**新 tier。每文件仍按 standing 准入（短条 + 链），禁止把第二文件当成教程垃圾桶。

`review_root` 用 **标量路径**（一主根）；需要多根时用数组但须声明 **主根**（Agent 默认写入主根）。

## 建议同属最小集

| 键 | 含义 | 默认 |
|----|------|------|
| `read_map_path` | Changing→Read 表 | `docs/protocol/READ-MAP.md` |
| `term_canon_path` | 概念术语表（glossary 形；可缺文件） | `docs/protocol/glossary.md` |
| `terminology_path` | 写法/译法表（可选；双语仓） | 空（未配则 resolve 不指向） |
| `decision_root` | ADR / History 索引树根（decision tier 落盘） | 空（未配则 resolve 空串） |
| `research_globs` | Research 读集 allowlist（调研/背景；**≠** Map / 默认 R0） | `[]`（空 = 消费方回退 `unmanaged_globs` ∪ `artifact_root/**`） |
| `budget_profile` | 预算档名 | `default` |
| `promote_requires_human` | 升格 standing/protocol 要人确认 | `true` |
| `config_path` | 本配置位置 | `.steward/docs.toml` |

`term_canon_path` / `terminology_path` / `decision_root` / `research_globs`：**缺文件或空数组 ≠ Scaffold gap**；scaffold **不强制**建术语表、ADR 树或填满 research。养词 → `term-canon.md`；ADR 字段/写点 B → `cn-ai-dev-decision-docs`；Research 读集语义 → `changing-read`（本键只定路径表，resolve **必须吐出**）。  
`decision_root` 例：`docs/adr`、`doc/adr`；树内索引页属 **decision**，不进默认 R0，除非 Changing→Read / 写点 B 命中。  
`research_globs` 例：`["**/notes/**","docs/design/**","docs/intro/**"]`；数组默认 **替换**（不作静默 append）；**禁止**用其内容去登 Map beachhead。

## earns a setting（加键三问）

1. 是否跨团队/跨仓真的不同？  
2. 是否本 skill **resolve 后会读**（路径/闸），而非「产品是什么」？  
3. 藏进代码/约定是否逼人 fork？  

三否 → **不进配置**，写进政策 references。身份字段（产品名/角色）禁止当 customize。

## Forbidden overrides（兼容红线 · 默认）

- 用配置 **关闭预算检查** 或把 checker 改成软通过仍标 done  
- `promote_requires_human=false` 作为仓默认且无具名豁免理由（高信任仓可显式覆盖，须写进 config 注释/ADR）  
- 把 `generated_root` 指到允许手改的树，或把 protocol 指回会被 update 覆盖的出厂包树  
- 用 overlay **关掉**「目录≠升格」或四条件  
- 把 `term_canon_path` 指到 artifact/distill 树并当默认读集（词条 home 须受管 protocol 候选，且仍目录≠升格）  
- 把 `decision_root` 指到 `protocol_roots` / standing 并默认灌进 R0（decision 非每会话站立）  
- toml 写了 `research_globs` 但 resolve **不吐出** / 消费方硬编码忽略（dead key）；或把 `research_globs` 当 Map beachhead / 实现环默认 R0（见 `changing-read`「Research 读集」）

## Resolve 规则（默认）

- **一份** resolve；Agent **不**手并 TOML、**不**私写 override 文件（除 documented first-run scaffold）。  
- Merge：shipped defaults ← project `.steward/docs.toml` ← user overlay（若有）。  
- 标量覆盖；数组默认替换（不作静默 append，除非键注释声明 append）。  
- **零覆盖可跑**（defaults work）≠ **已 scaffold**：defaults 仅应急；目标仓应落 `.steward/docs.toml` + P0 文件。  
- 域 pack 公开面（如 `packs/.../docs/scenarios.md`）**不是**本表替代；与 `protocol_roots` **分表**。  
- Declare-in-config 但 skill 硬编码忽略 = **dead key 缺陷**。  
- Resolve 后若存在空 `.steward/` 或目录在而 toml 无 → **强制 Scaffold gap**（见 `checkers.md`）。

## 配置片段

```toml
# .steward/docs.toml
standing_paths = ["AGENTS.md"]
protocol_roots = ["docs/protocol"]
review_root = "docs/review"
artifact_root = "docs/design"
generated_root = "docs/generated"
# term_canon_path = "docs/protocol/glossary.md"   # optional; missing file ≠ scaffold gap
# terminology_path = "docs/i18n/terminology.md"  # optional bilingual spelling table
# decision_root = "docs/adr"                     # optional ADR/History tree; missing ≠ scaffold gap
# research_globs = ["**/notes/**", "docs/design/**"]  # optional; empty → derive unmanaged∪artifact
# standing_paths = ["AGENTS.md", "CONSTRAINTS.md"]  # split only when standing admission earns it
promote_requires_human = true
budget_profile = "default"

[index]
map = "docs/MAP.md"
status = "STATUS.md"
```
