# Skillware design — sample prompts

**分工：** 你给**需求级开口** → `cn-skillware-design` 产出**设计定稿**（MVP / OOS / 六块合同由 skill 补全）。

| 文档 | 用途 |
|------|------|
| **[../scenarios.md](../scenarios.md)** | **主入口**：多场景「这种输入就够了」 |
| **[../architecture.md](../architecture.md)** | 用法架构图 / 文档分层 |
| **本文件 A** | 一条通用轻开口（与 scenarios §2 同级；评测常用） |
| **本文件 B** | A股投研**重开口**（目录/门禁已写死，少追问） |

日常新产品：**优先打开 scenarios**，不必先写满本文件 B。

---

## A. 通用 boss pipeline（轻开口 · 域无关）

```text
/design-skillware

想做一个多阶段 skill 流水线：需求 → 设计 → 任务 → 验收。
产物要落盘，断了能续跑；别只靠聊天说 done。
团队要能改模板，升级别把改动冲掉。
先 Cursor + Claude Code。
不做行情下单，不做 agent 工具/记忆深写，不做 CI 金丝雀拓扑。
```

等价长写法（评测/严格复现可用）：

请按 `cn-skillware-design` 编排（不要写玩具 SKILL.md 脚手架，不要做 agent 应用工具/记忆深写，不要做业务代码变更计划）：

设计一个 **boss 级 pipeline skillware**：从需求到可审产物的多阶段流水线；产物落盘可续跑；存在性/结构用脚本否决；判断用独立 verifier；项目可覆盖 artifact DAG 且升级不丢 custom；目标宿主至少 Cursor + Claude Code。

给出：产品形状、Surface map、Determinism table、配置三分、Artifact DAG、Verification tiers、Host matrix、Stress/Pivot。

定稿对照：[boss-pipeline-smoke.md](./boss-pipeline-smoke.md)

---

## B. A股投研 · 外围总开口（重开口 · 原 1–10 合并）

> 已把三分路径、源策略闸、宿主降级写进开口；适合少追问、对齐既有定稿。日常新产品优先用 [scenarios](../scenarios.md) 或本文件 A。

```text
/design-skillware

设计「A股个股投研」pipeline skillware（只设计不实现、不荐股、不做行情/下单）：

【产品】
- 阶段：brief → thesis → risks → review；默认跑完一阶段就停
- 产物根：.research/<ticker>/（含 sources.yaml、.meta/resume.json）
- 入口 index-only；不要「教你炒股」单 SKILL.md；agents/ 默认不要
- description 写清投研流水线+源策略；Tier2 防撞「炒股百科」玩具 skill；禁双路由器 always-on

【目录三分 — 必须】
- 出厂包：skills/commands/scripts/templates/schema（会被 update 覆盖）
- 安装态：_research/config.toml + scripts/ + schema/
- 团队定制（升级幸存）：_research/custom/
    sources.toml（黑名单 / high|mid|low）
    policy.toml、templates/、rubrics/review.md
- 产物（升级永不删）：.research/<ticker>/… ；可选 .research/_index/、_baskets/<id>/
- 模板优先级：custom/templates → 出厂 templates；禁止把模板放进 .research/

【源策略与门禁】
- 黑名单域名不得写入 brief/thesis/sources
- 自称完成须含 ≥1 高优源；低优仅 supplement 并标 tier
- 正文 URL ⊆ sources.yaml（cite-sync，防清单干净正文夹带）
- 脚本：check-artifacts + check-sources（deny-blacklist / require-high / cite-sync）
- 质量 OK：checker 绿后独立 verifier；作者不自批

【升级与宿主】
- update 后必须 /research-setup：重建 layer1、migrate custom、禁止 rm custom 或 .research
- Forbidden overlay：关黑名单闸、关 require-high、checker 改软通过
- Host：Cursor + Claude；Claude 可用 Stop hook；Cursor 无 hooks 则降级脚本+verifier，文档化 gap，不得假装对等

【可选进阶 — 有需求再打开】
- 付费/API 源：密钥只进环境变量或宿主密钥库，禁止写入 custom/.research；custom 只留「需哪类凭证」指针
- 大附件：PDF/截图进 .research/<ticker>/evidence/，sources 只留指针；gitignore 大文件
- 外发纪要：加人闸；脚本只保证结构+源策略，不签发可投资结论
- 一篮子股票：票仍按 .research/<ticker>/；篮子清单进 custom/universe.toml；汇总进 .research/_baskets/<id>/

输出定稿到 packs/cn-skillware/docs/design/（目录合同对齐 a-share-equity-research.md §7）。
```

### 原开口对照（已并入 B，不必再拆贴）

| 原# | 主题 | 并入位置 |
|-----|------|----------|
| 1 | 三分 + 黑名单/高优 | 【目录三分】【源策略】 |
| 2 | cite-sync | 【源策略】 |
| 3 | 多宿主 hooks 降级 | 【升级与宿主】 |
| 4 | resume 续跑 | 【产品】`.meta/resume.json` |
| 5 | API Key | 【可选】付费源 |
| 6 | 外发人闸 | 【可选】外发 |
| 7 | 路由/Tier2 | 【产品】description |
| 8 | update→setup | 【升级与宿主】 |
| 9 | evidence 附件 | 【可选】大附件 |
| 10 | 多票篮子 | 【可选】一篮子 |
