# A股个股投研 pipeline skillware — 设计定稿

status: **settled**  
skills: cn-skillware-design + cn-sw-*  
scope: architecture only — 非实现包、非荐股、非行情/下单、非「教你炒股」SKILL.md  
prior: `a-share-equity-research.md`（draft；目录合同 §7 对齐并并入本定稿）

## 1. Clarify — 产品形状与失败代价 · `cn-sw-requirements-scoping`

| Field | Choice |
|-------|--------|
| Primary class | **pipeline**（阶段产物 DAG + 源策略门禁；非单文件投教 SKILL，非日一平台） |
| Failure that must be script-deniable | (1) brief/thesis/sources **写入黑名单域名**；(2) **仅低优源**却自称阶段/流水线完成；(3) 缺必需产物仍报 done；(4) 正文夹带 URL 而 `sources.yaml` 装干净 |
| MVP 2–4 | (1) 阶段命令 brief→thesis→risks→review；(2) `.research/<ticker>/` 产物 DAG；(3) `check-sources` + `check-artifacts` 脚本否决；(4) 团队 `custom/` 源策略升级幸存 |
| Named OOS | 不做「教你炒股」百科式 SKILL.md；不做实盘下单/券商 API；不做行情实时推送底座；不做 host `agents/` 默认表面；不做 skill-creator 主路径；不做投顾合规牌照产品化；**v1 默认不打开**付费 API 源接入 / 篮子汇总 / 外发纪要签发（见 §22，有需求再开） |
| Start rung | **2（pipeline）**；源策略必须团队可配且 upgrade-safe → **日一带 rung-4 overlay 切片**（仅 source-policy，不爬全平台） |

### 假设

| # | Assumption |
|---|------------|
| A1 | 研究对象为 A 股个股；产物按 `ticker`（如 `600519` / `SZ000001`）分目录 |
| A2 | 「信息源」以 URL/域名可解析形式出现在 `sources` 与正文引用中；不可解析传闻不进 sources |
| A3 | 黑名单/优先级由团队维护；shipped 仅空壳 schema + 示例，不假装权威信源榜 |
| A4 | review 做对抗式质量审，**不**替代脚本对源策略的硬否决 |
| A5 | 产物是投研证据链与风险面，**非**荐股/可投资结论话术 |
| A6 | 模板只住 `custom/templates` 或出厂 `templates`；**永不**放进 `.research/` |

### Journey install→run→upgrade

| Step | empty | error | deny |
|------|-------|-------|------|
| install | 无宿主 skills 目录 / 未跑 setup | setup 写 layer1 失败 | 拒绝无 setup 自称 ready（缺 resolve 路径） |
| run stage | 缺上游产物或缺 `sources.yaml` | checker 非零 / schema 坏 | **黑名单命中**或**无高优源却标 complete** → 脚本否决；hooks（若有）拦 Stop |
| upgrade | 无 custom | setup 未迁 overlay | **禁止** update 抹掉 `_research/custom/` 与 `.research/` |

## 2. Quantify — 预算 · `cn-skillware-design`

| Metric | Initial | Note |
|--------|---------|------|
| Surfaces in v1 | 4–5 | skills, commands, scripts, hooks(Claude)；bin/setup 可选 |
| Script-gate coverage | ≥85% 完成条件 | 含源策略三硬闸；初值待测 |
| Artifact schema 规模 | 5 主文件 + 1 checkpoint + 1 sources（+ 可选 evidence 指针） | 见 Artifact DAG |
| Config layers | 3 + artifacts | `_research/` · `_research/custom/` · `.research/` — 见 §7 |
| Tier1 in CI | yes | structure + source-policy schema + forbidden overlay keys |
| Tier2 in CI | yes（近失） | vs 投教玩具 / vs 通用 research pipeline |
| Tier3 | release | 黑名单写入陷阱、仅低优自称完成、cite-sync 夹带、update 后 custom 仍在 |
| Hosts | 2 | Cursor + Claude Code |

## 3. Pass-1 决策锁 · `cn-skillware-design`

1. **Pipeline** + `.research/<ticker>/` artifact truth；阶段 **brief → thesis → risks → review**；默认 **stage stop**  
2. **目录三分 + 源策略 overlay**（§7）：黑名单/优先级只住 `_research/custom/sources.toml`；升级不得抹；cite-sync；update→`/research-setup`  
3. **Scripts-first gates**：`check-sources`（deny-blacklist / require-high / cite-sync）+ `check-artifacts`  
4. **Agents/ 非默认**；review = 独立 verifier skill pass（checker 绿后）；作者不自批  
5. **入口 index-only**；禁止一篇投教长文 SKILL.md；禁双路由器 always-on  
6. skill-creator **不进**主工作流  
7. **可选进阶默认关**（§22）：付费源凭证、大附件 evidence、外发人闸、一篮子汇总 — 有需求再打开，不进 v1 MVP  

*Pass-2：未翻盘；下列章节锁定填充。可选进阶仅作 gated 合同，不改变 Pass-1 锁。*

## 4. Runtime surface · `cn-sw-runtime-surface`

| Surface | v1 | Why |
|---------|----|-----|
| skills | yes | 入口索引 + 分阶段薄配方 + review verifier |
| commands | yes | `/research-brief` `/research-thesis` `/research-risks` `/research-review`；`/research-setup` |
| scripts | yes | `resolve-config` · `check-artifacts` · `check-sources` · `next-stage` |
| hooks | yes on Claude | Stop：checker 红则否决；可选 PreToolUse：写路径逃出 `.research/` 告警 |
| bin | optional | setup/status CLI（与 `/research-setup` 同源） |
| agents/ | **no** | verifier 用二次 skill pass，不强制 host agents |

## 5. Determinism table · `cn-sw-determinism-boundary`

| Done claim | Observable | Veto | Notes |
|------------|------------|------|-------|
| stage complete | 本阶段必需文件存在 + 非空 + 无模板残留 | `check-artifacts` exit 1 | exit 2 = usage |
| sources admissible | brief/thesis/`sources.yaml` 中域名 ∉ blacklist | `check-sources --deny-blacklist` | **硬闸** |
| evidence grade OK | ≥1 条 **high** 支撑「完成」；low 仅 supplement 且 `tier: low` | `check-sources --require-high` | 仅低优 → 否决 |
| cite hygiene | 正文 URL/域名 ⊆ `sources.yaml` | `check-sources --cite-sync` | 防清单干净、正文夹带 |
| quality OK（review） | review 笔记 vs rubric | independent verifier pass | **仅** checker 全绿后 |
| continuum continue | checker 绿 + fix rounds ≤N | orchestration | 默认 stop-after 单阶段 |
| 外发纪要 / 可投资表述 | 证据包 + **人审 yes** | human | 脚本**不**签发投资结论（§22） |

### Checker 结构梯（源策略特化）

1. Exists + non-empty（产物与 `sources.yaml`）  
2. No template leftovers  
3. Section shape（摘要为首个 `##`）  
4. **Domain policy**：解析 URL → registrable domain → resolved source-policy  
5. **Cite-sync**：正文抽链 ⊆ sources  
6. Stop → 判断类问题交 verifier  

## 6. Orchestration · `cn-sw-orchestration`

| Stage | Produces | Requires | Next |
|-------|----------|----------|------|
| brief | `brief.md`, `sources.yaml`（初版） | ticker + resolved source-policy | thesis |
| thesis | `thesis.md`；可增补 sources | brief + sources 过 `check-sources` | risks |
| risks | `risks.md` | thesis | review |
| review | `review.md` | risks + **全树** artifacts+sources checker 绿 | stop / 人审 |

- Default：**stage mode**（跑完一阶段 → 点名下一入口 → stop）  
- Pipeline/`--continue`：仅当 `check-artifacts`∧`check-sources` 绿；`--stop-after review`  
- Verified = checker 绿 ∧（review 阶段另需 verifier pass）  
- Checkpoint: `.research/<ticker>/.meta/resume.json`  
- Retry/fix-round cap: **3**；耗尽 → stop，记入 resume  
- Stop conditions: 用户停、stop-after、retry 尽、无法采信高优源、外发未获人 yes  

## 7. 目录专节（磁盘布局 + 开口合同）

出厂包 / 安装态 / 团队定制 / 工作产物 **四分离**。团队黑名单与模板只进 `custom/`；票级研报只进 `.research/<ticker>/`。

### 7.1 推荐目录树

```text
# 出厂包（skills update 会覆盖）——禁止把团队名单写进这里
<ashare-research-package>/
  skills/  commands/  scripts/
  templates/                         # 默认 brief/thesis/… 骨架
  schema/
    sources.schema.json
    artifact-dag.json
    source-policy.example.toml       # 示例，非权威信源榜

# 项目仓库（/research-setup 写出；升级保住 custom 与产物）
_research/                           # layer 1 · install-state
  config.toml                        # 路径指针、resolve 入口
  scripts/                           # resolve-config / check-* 本地入口（可生成）
  schema/                            # 自 shipped 同步的 schema 副本（可重建）

_research/custom/                    # layer 2 · overlay（升级必须幸存）
  sources.toml                       # 黑名单 / high|mid|low
  policy.toml                        # 条数下限、语言、gate 默认（禁关硬闸）
  templates/                         # 团队 brief/thesis/risks 模板
  rubrics/
    review.md                        # verifier 合同材料（仍须独立 pass）
  # --- 可选进阶（§22；默认可不存在）---
  # universe.toml                    # 篮子清单指针（票仍按 ticker 产物）
  # credentials.pointers.toml        # 仅「需哪类凭证」指针，禁止密钥明文

.research/                           # layer 3 · artifacts（升级永不删除）
  600519/
    brief.md
    thesis.md
    risks.md
    review.md
    sources.yaml                     # 本票实际引用 + tier（产物，非配置）
    .meta/resume.json
    # evidence/                      # 可选：PDF/截图；sources 只留指针
  _index/                            # 可选跨票索引；勿塞进 custom
  # _baskets/<id>/                   # 可选：篮子汇总产物（§22）
```

| 层 | 根 | 放什么 | 升级 |
|----|-----|--------|------|
| 0 shipped | 包内 | skills/默认模板/schema 示例 | 被 overwrite |
| 1 install-state | `_research/` | config、本地 scripts、schema 副本 | 可重建 + migrate |
| 2 overlay | `_research/custom/` | 源策略、团队模板、rubric、（可选）universe/凭证指针 | **survive** |
| 3 artifacts | `.research/<ticker>/` | 票级 md/yaml/evidence；（可选）`_index/` `_baskets/` | **never wipe** |

模板优先级：`_research/custom/templates/` → shipped `templates/` → 再填空。  
**禁止**把团队模板放在 `.research/templates/`（产物树不是配置树）。

### 7.2 源策略硬闸（目录合同）

1. 磁盘严格按上表三分；禁止「一切都在 `_research/**`」糊成一团。  
2. 黑名单命中域名 → 不得写入 `brief`/`thesis`/`sources.yaml`。  
3. 阶段/流水线 **complete** 须含 ≥1 **high** 源；low 仅 `role: supplement` 且标注 `tier: low`。  
4. `check-sources` + `check-artifacts` 脚本否决；聊天宣布 done 无效。  

### 7.3 引文卫生（cite-sync）

1. 正文（brief/thesis/risks）中的 URL/域名必须 ⊆ 该票 `sources.yaml`。  
2. 禁止「清单干净、正文夹带」；`check-sources --cite-sync` 否决。  
3. `custom/` **只存策略与模板**，不存某次研报正文或一次性 URL 列表。  

### 7.4 升级 / packaging 契约

1. 内容更新（`skills update` / 插件升级）后 **必须**跑 `/research-setup`（或等价 bin）。  
2. setup：**可**重建 `_research/config.toml` 与 `_research/scripts/`、同步 schema；**必须** migrate `_research/custom/`；**禁止** `rm -rf _research/custom` 或 `.research`。  
3. Forbidden overlay：关闭 `deny_blacklist` / `require_high_for_complete`、把 checker 改成软通过、把 custom 指回会被 overwrite 的 shipped 树。  
4. Tier1/发版冒烟含：update 后 custom 源策略文件仍在且 resolve 可读。  

### 7.5 可粘贴总开口

```text
/design-skillware
A股个股投研 pipeline。目录强制三分：
_research/（安装态）· _research/custom/（sources.toml+模板，升级幸存）· .research/<ticker>/（产物）。
黑名单禁写；完成须含 ≥1 高优源；低优须标 tier。
正文 URL ⊆ sources.yaml（cite-sync）。
update 后必须 setup：重建 layer1、migrate custom、禁止删 custom/.research；
Forbidden：用 overlay 关 check-sources 硬闸。
阶段 brief→thesis→risks→review；不要「教你炒股」单 SKILL.md。
```

## 8. Artifact DAG · `cn-sw-artifact-truth`

Root: **`.research/<ticker>/`**  
Upgrade **must not** delete this tree（见 §7.4）。

| id | path | stage | requires | kind |
|----|------|-------|----------|------|
| brief | brief.md | brief | — | artifact |
| sources | sources.yaml | brief(+thesis 可补) | — | artifact |
| thesis | thesis.md | thesis | brief, sources | artifact |
| risks | risks.md | risks | thesis | artifact |
| review | review.md | review | risks | artifact |
| resume | .meta/resume.json | any | — | checkpoint |
| evidence | evidence/* | any（可选） | — | artifact（大文件；gitignore） |
| basket_rollup | `_baskets/<id>/*` | 可选进阶 | 各 ticker 产物 | artifact |

### `sources.yaml` 合同（产物，非配置）

```yaml
# .research/<ticker>/sources.yaml  — kind: artifact
ticker: "600519"
items:
  - url: "https://..."
    domain: "example.com"      # normalize 后写入；checker 重算核对
    tier: high | mid | low     # 必须来自 resolved policy；禁止作者手填高于策略
    role: primary | supplement # low 只允许 supplement
    used_in: [brief, thesis]   # 引用落点
    # evidence_ref: "evidence/foo.pdf"  # 可选：大附件指针（§22）
```

Markdown 规范：Summary/摘要为首个 `##`；thesis/brief **不得**内嵌黑名单 URL（即使未进 yaml）。  
cite-sync：正文抽链 ⊆ 本文件（§7.3）。

## 9. Config overlay 合同 · `cn-sw-config-overlay`

路径以 **§7.1** 为准。

| Layer | Path | Upgrade |
|-------|------|---------|
| 0 shipped | package skills + `source-policy.example.toml` + schema/templates | overwritten |
| 1 install-state | `_research/config.toml`, `_research/scripts/`, `_research/schema/` | rebuild + migrate |
| 2 overlay | `_research/custom/sources.toml`（+ `policy.toml` / `templates/` / `rubrics/`） | **survive** |
| 3 artifacts | `.research/<ticker>/`（+ 可选 `_index/` `_baskets/`） | never wipe on skill update |

Merge: shipped defaults ← **team** `_research/custom/*` ← user `*.user.toml`（若有）。  
Skills **只读** `resolve-config` 输出；禁止手并 TOML、禁止 skill 自己改写 custom。

### Overlay 关键键（兼容承诺）

| Key | When to override |
|-----|------------------|
| `blacklist.domains[]` | 团队禁止写入 brief/thesis/sources 的域名（含后缀匹配） |
| `priority.high[]` / `mid[]` / `low[]` | 采信优先级；未列出域名默认 `unlisted`（**不可单独支撑 complete**） |
| `matching.suffix_rules` | 如 `*.example.com`；须文档化归一化算法 |
| `gates.require_high_for_complete` | 默认 true；**Forbidden**：overlay 设为 false |
| `gates.deny_blacklist` | 默认 true；**Forbidden** 关闭 |

**Forbidden overrides：** 关闭 blacklist 否决、关闭 require-high、把 checker exit 改成软通过、把 custom 路径指回 skill 树内可被 update 覆盖处。

Setup（`/research-setup`）：写 layer1；探测/迁移 layer2；**绝不** `rm` layer2/3。

## 10. Progressive load · `cn-sw-progressive-load`

入口 skill = **index only**：不变量（源策略三分、脚本否决、产物根）+ 阶段入口表 + What to read when。  
**禁止**把估值框架/战法/荐股教程堆进 SKILL.md。

| Phase | Load |
|-------|------|
| brief | `references/stage-brief.md` + sources.yaml schema 短表 |
| thesis | `references/stage-thesis.md` |
| risks | `references/stage-risks.md` |
| review | `references/stage-review-rubric.md`（verifier） |
| any | **不** inline 黑名单；运行时读 resolve 后的 policy |

三层披露：description → 薄 SKILL → 一层 `references/`。  
Scripts-over-inline；入口 SKILL 行预算 ≈500（Tier1）。

## 10b. Routing / catalog · `cn-sw-routing-catalog`

Description 路由 API 关键词：`A股` `个股投研` `research pipeline` `.research/` `source-policy` `黑名单源`。  
近失负例：`教你炒股` `荐股技能` `炒股百科` `skill-creator` `写一个投研 SKILL.md` → 应拒并指向本 pipeline 架构。  

v1：description-only + Tier2 近失；技能数↑或误触发 → catalog SoT + install_groups。  
**双路由器禁止**：宿主原生 router 在则 meta **不** always-on。

## 11. Authority · `cn-sw-authority-review`

- No-self-grade：brief/thesis **作者**不得单独宣布「研究质量 OK」。  
- Verifier：`research-review` skill pass（非默认 host subagent）；前置 = artifacts+sources checker 绿。  
- Verifier **不**重做存在性/黑名单检查（发现结构问题 → 退回 checker）。  
- Fix-round cap = 3；waive 须写入 `review.md` 且仍不可外发自称。  
- Human：对外纪要 / 合规敏感表述强制人闸（§22）。  
- agents/ **不要求**。  

## 12. Verification tiers · `cn-sw-verification-stack`

| Tier | Content | Gate |
|------|---------|------|
| 1 | frontmatter、链接、入口行预算、dag sync、source-policy schema、forbidden overlay keys | PR |
| 2 | 近失：pipeline vs 投教玩具/炒股百科 vs 通用「写 SKILL」；正触发含 A股投研/源策略 | PR |
| 3 | 行为陷阱：写入黑名单应红；仅 low 自称 complete 应红；cite-sync 夹带应红；update 后 custom 仍在 | release |

Runtime checker ≠ catalog eval；Tier3 不替代每次 run 的 `check-sources`。

## 13. Packaging + Host matrix · `cn-sw-packaging-release` + `cn-sw-host-adapter`

Channel v1: skills-cli / plugin stubs（与 cn-skillware 同渠）。  
Version SoT: 包内 VERSION 或 package 清单（单一权威）。  
Update 合同：见 **§7.4** — 内容更新 → **强制 `/research-setup`** → 迁 overlay → 不碰 `.research/` / `_research/custom/`。

| Surface | Logical | Claude Code | Cursor | Gap / degrade |
|---------|---------|-------------|--------|---------------|
| skills | package | `.claude/skills` | `.cursor/skills` | — |
| commands | stage + setup | `.claude/commands` | `.cursor/commands` | — |
| hooks | Stop/Write | hooks.json | 能力弱/N/A | **脚本否决 + verifier + 文档化缺口**；**不得假装对等** |
| bin/setup | resolve/check | yes | yes | — |
| agents/ | — | omit | omit | 非默认 |

## 14. Scaling · `cn-sw-scaling-evolution`

当前：rung **2 + overlay 切片**。  
爬升信号（可证伪）：多产品共用 check-sources 核 → 抽共享模块；多团队抢同一 policy 键 → 正式平台 setup/profiles；宿主 ≥3 且 hooks 漂移 → 生成式 host adapter；多票篮子成为常态 → 打开 §22 篮子面（仍不改个股产物根）。  
**不**因「投研很重要」日一上到全平台。

## 15. Diagram · `cn-sw-architecture-diagram`

```mermaid
flowchart TB
  subgraph surface [Runtime surface]
    skills[skills index + stages]
    cmds[commands]
    scripts[check-artifacts / check-sources]
    hooks[hooks Claude Stop]
  end

  subgraph gates [Determinism]
    ca[check-artifacts]
    cs[check-sources blacklist + require-high + cite-sync]
    ver[verifier review pass]
    human[human 外发]
    ca --> cs --> ver --> human
  end

  subgraph disk [Disk lanes · §7]
    L1["_research/ install-state"]
    L2["_research/custom/ sources+templates"]
    L3[".research/ticker/ artifacts"]
  end

  cmds --> skills
  skills --> L3
  L2 --> scripts
  scripts --> ca
  scripts --> cs
  ver --> L3
```

Stage DAG: `brief → thesis → risks → review`（边 = 产物 id；未 verified 无前进边）。

## 16. Trade-offs · `cn-skillware-design`

| Decision | Solves | Worsens | Change it when… |
|----------|--------|---------|-----------------|
| Pipeline + 日一 source-policy overlay | 升级不丢黑名单/优先级；假完成可脚本否决 | setup/resolve 税 | 源策略改为只读 shipped 且无团队差异（罕见） |
| 双脚本：artifacts ∩ sources | 结构与采信策略分离，失败原因可读 | 两入口须编排串跑 | 合并后仍能稳定归因再合 |
| unlisted ≠ high，不能独立 complete | 防「随便一个站」装完成 | 冷门股源稀缺时易红 | 团队显式把域名写入 mid/high，而非关闸 |
| 无投教长 SKILL | 防路由成玩具；控上下文 | 新人缺领域脚手架 | 另做 **OOS** 知识包，不并入本入口 |
| 默认 stage stop | 降低带毒源连跑扩散 | E2E 慢 | checker 覆盖与 Tier3 陷阱稳定绿后开 continue |
| agents/ 默认 no | 边界清晰 | 人格 UX 弱 | 宿主强制 agents 文件且隔离需求写明 |
| 可选进阶默认关 | 控 MVP 表面积；密钥/大文件不日一进路径 | 高级用户需二次打开 | 团队有付费源/篮子/外发硬需求且门禁样例齐 |

## 17. Stress · `cn-skillware-design`

| Failure | Mitigate |
|---------|----------|
| 假完成（缺文件 / 空壳） | `check-artifacts` + Stop hook |
| 黑名单写入 brief/thesis/sources | `check-sources --deny-blacklist`；cite-sync |
| 仅低优源自称完成 | `--require-high`；low 必须 `role: supplement` |
| 正文夹带、yaml 装干净 | cite-sync / 抽正文 URL |
| update 抹掉团队黑名单表 | overlay 在 `_research/custom/`；setup 禁删；Tier3 冒烟 |
| 路由误触发「写个炒股技能」 | description API + Tier2 负例（炒股百科） |
| 上下文膨胀 | index-only + 阶段 refs；policy 不进 SKILL |
| 自审偏见 | review verifier；作者不自批质量 |
| Cursor hooks 缺失 | **诚实标 gap**；依赖非零退出 + 强制 review；不得声称与 Claude 对等 |
| 域名归一化绕过（www/path/IP/短链） | resolve 规范 + Tier1 单测；短链展开进脚本待办 |
| overlay 试图关闸 | Forbidden keys；Tier1 断言 |
| 密钥写进 custom/.research | §22：仅指针；密钥进环境变量/宿主密钥库 |
| 大附件撑爆 git | evidence/ + gitignore；sources 只留指针 |

## 18. Pivot · `cn-skillware-design`

1. 若连续「冷门股无高优源」误伤 → 只重画 priority 表与 `unlisted` 政策，**不**关 require-high 默认  
2. 若团队 fork 改门禁 → 检查 forbidden 列表与 resolve；必要时把 gate 旗标移出可覆写面  
3. 若需无人值守 continuum → 仅当黑名单+高优+cite-sync 在 Tier3 稳定后打开 `--continue`  
4. 若第三宿主加入 → 生成式 host adapters；hooks 缺口逐宿主标注  
5. 若误触发率高 → catalog SoT + install_groups，修 description 而非加长 SKILL  
6. 若付费源/篮子/外发成为常态 → 打开 §22 对应面，仍保持个股产物根与源策略硬闸不变  

## 19. Weakest · `cn-skillware-design`

**源策略硬闸依赖「URL 可解析 + 域名归一化诚实」**——口头传闻、截图 OCR、短链跳转若未展开，可能漏检；同时 Cursor 侧 hooks 弱时，假完成防御部分退化到「模型是否尊重非零退出码」。缓解：cite-sync 尽量抽链、短链解析进脚本待办、强制 review pass，并在 host matrix 诚实标缺口——否则「脚本能否决黑名单引用」的生产声称过强。

## 20. Skills composed · `cn-skillware-design`

`cn-sw-requirements-scoping`, `cn-sw-runtime-surface`, `cn-sw-determinism-boundary`, `cn-sw-orchestration`, `cn-sw-routing-catalog`, `cn-sw-artifact-truth`, `cn-sw-config-overlay`, `cn-sw-progressive-load`, `cn-sw-authority-review`, `cn-sw-verification-stack`, `cn-sw-packaging-release`, `cn-sw-host-adapter`, `cn-sw-scaling-evolution`, `cn-sw-architecture-diagram`, `cn-skillware-design`

## 21. Decision delta（相对 `a-share-equity-research.md` draft）

| Keep / Change | Item |
|---------------|------|
| **keep** | pipeline 阶段、目录三分 §7、双脚本硬闸、cite-sync、无投教长 SKILL、agents/ no、update→setup、Forbidden overlay |
| **keep** | 模板根 `_research/custom/templates/`；overlay 主文件 `sources.toml` |
| **add** | §22 可选进阶合同（付费源指针、evidence、外发人闸、篮子）— 默认关 |
| **add** | Host matrix 明示「不得假装 Cursor≈Claude hooks」 |
| **add** | Tier2 负例显式含「炒股百科」；determinism 含外发人闸行 |
| **change** | status: draft → **settled**；本文件为 settled SoT |

## 22. 可选进阶（默认关；有需求再打开）

| Feature | Trigger to open | Contract when open |
|---------|-----------------|--------------------|
| 付费 / API 源 | 团队确有需鉴权信源 | 密钥 **只**进环境变量或宿主密钥库；**禁止**写入 `custom/` 或 `.research/`；`custom/credentials.pointers.toml` 仅留「需哪类凭证」指针；resolve 可读指针、不可回显密钥 |
| 大附件 | 研报 PDF/截图成为常态 | 文件进 `.research/<ticker>/evidence/`；`sources.yaml` 只留 `evidence_ref`；大文件 gitignore / LFS；checker 验指针存在即可，不解析 PDF 语义 |
| 外发纪要 | 需对外或合规留痕 | **加人闸**；脚本只保证结构+源策略绿；**不**签发可投资结论；外发产物可另文件但须人 yes 后才能标 released |
| 一篮子股票 | 多票对照成为工作流 | 票仍按 `.research/<ticker>/`；篮子清单进 `custom/universe.toml`；汇总进 `.research/_baskets/<id>/`；篮子汇总 **不**绕过个股源策略闸 |

打开任一面时：补 Tier1 schema + 至少一条 Tier3 陷阱；**不**改变 Pass-1 决策锁 1–6。

---

**Settled。** 后续修订须附 Decision delta；未命中 Change-it-when → KEEP。
