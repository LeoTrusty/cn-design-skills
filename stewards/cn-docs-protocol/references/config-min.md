# 最小路径配置（目标仓）

Skill **只读一份 resolve 结果**；缺文件则用下表默认——但 **空 `.steward/` / 缺 toml 必须报 Scaffold gap**，不得静默当成「已 scaffold」。机检：`scripts/resolve_docs_config.py` · `check_scaffold_p0.py`。

每个键是 **兼容承诺**（须同时：跨仓会变、是 skill **消费的输入**、藏起来会逼 fork）。布尔功能开关默认 **不加**。

## 必配（最小集 · 默认）

| 键 | 含义 | 默认例 |
|----|------|--------|
| `standing_paths` | 每会话站立 | `["AGENTS.md"]` |
| `protocol_roots` | 受管协议面根（候选区，**≠**自动升格） | `["docs/protocol"]` |
| `review_root` | 审阅规则/产物根（二次开发常改） | `"docs/review"` |
| `index.map` | Map | `docs/MAP.md` |
| `index.status` | Status | `STATUS.md` |
| `artifact_root` | 定稿/阶段产物 | `docs/design` |
| `generated_root` | 生成物（禁手改） | `docs/generated` |
| `unmanaged_globs` | 明确不管 | `["**/notes/**","**/distill/**","**/CHAT*"]`；家族仓常加 `docs/intro/**` |

`review_root` 用 **标量路径**（一主根）；需要多根时用数组但须声明 **主根**（Agent 默认写入主根）。

## 建议同属最小集

| 键 | 含义 | 默认 |
|----|------|------|
| `read_map_path` | Changing→Read 表 | `docs/protocol/READ-MAP.md` |
| `term_canon_path` | 概念术语表（glossary 形；可缺文件） | `docs/protocol/glossary.md` |
| `terminology_path` | 写法/译法表（可选；双语仓） | 空（未配则 resolve 不指向） |
| `budget_profile` | 预算档名 | `default` |
| `promote_requires_human` | 升格 standing/protocol 要人确认 | `true` |
| `config_path` | 本配置位置 | `.steward/docs.toml` |

`term_canon_path` / `terminology_path`：**缺文件 ≠ Scaffold gap**；scaffold **不强制**建术语表。养词规矩见 `term-canon.md`。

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
promote_requires_human = true
budget_profile = "default"

[index]
map = "docs/MAP.md"
status = "STATUS.md"
```
