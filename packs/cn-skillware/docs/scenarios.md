# cn-skillware：场景开口怎么用

> **本 pack 自定义用法入口**（对齐 `cn-ai-dev/docs/scenarios.md`）。  
> **输入够用即可** → `/design-skillware` / `cn-skillware-design` **产出**定稿（含 MVP、OOS、六块合同）。  
> 不要把定稿章节当成开口作业。  
> 用法架构总图 → [architecture.md](./architecture.md)；重开口样例 → [design/simple_prompt.md](./design/simple_prompt.md)。

## 怎么用（别人第一次打开就跟这条）

1. 打开本页，复制某一场景「这种输入就够了」块，按需改域名/阶段名。  
2. 跑 `cn-skillware-design` / `/design-skillware`（或 agent `cn-skillware-orchestrator`）。  
3. 定稿落到 `docs/design/<product>.md`（或你的项目约定路径）。  
4. 信息不够时由 skill **追问**；不必事先写满 MVP/OOS 表。

| 场景 | 产品主类倾向 | 主要怕什么 |
|------|--------------|------------|
| [1 单 skill 可安装](#1-单-skill-可安装可验证) | single | 假完成、无脚本 |
| [2 通用 boss pipeline](#2-通用-boss-pipeline) | pipeline | 假完成、升级擦配置 |
| [3 事故复盘流水线](#3-事故复盘流水线) | pipeline | 缺时间线/动作项仍报 done |
| [4 API / 设计评审流水线](#4-api--设计评审流水线) | pipeline | 无裁决行、自审通过 |
| [5 合规 / 安全检查清单 skill](#5-合规--安全检查清单-skill) | single→pipeline | 清单空勾选、无证据路径 |
| [6 团队 overlay 升级不丢](#6-团队-overlay-升级不丢) | 任意 + overlay | update 抹 custom |
| [7 多宿主投影诚实缺口](#7-多宿主投影诚实缺口) | 任意 + host | 假称 hooks 对等 |
| [8 入口太长 / 路由乱](#8-入口太长--路由乱) | pipeline/platform | 上下文膨胀、误触发 |
| [9 何时升平台](#9-何时升到平台) | scaling | 第一天做模块市场 |
| [10 会议纪要→动作项](#10-会议纪要--动作项) | pipeline | 聊天交接、无 resume |
| [负例：不该用本 pack](#负例不该用本-pack-的开口) | — | 走错域 |

---

## 1. 单 skill 可安装可验证

**何时：** 一件事一个入口，但仍要可装、可脚本否决，不是「一篇提示词」。

```text
/design-skillware

想做一个「变更说明 / changelog」skill 产品（只设计不实现）：
- 从 git 范围或 PR 描述生成结构化变更说明，落盘到项目约定路径
- 缺必填节或残留 TODO 时不能自称完成，要脚本能红
- 团队能改章节模板，升级别冲掉
- 先 Cursor；Claude 有更好
- 不做自动发版、不做 changelog 网站
```

Skill 会补：单 skill 表面、checker 合同、轻量三分或明示 v1 无 overlay 的代价。

---

## 2. 通用 boss pipeline

**何时：** 多阶段、产物 DAG、默认定点停；域无关骨架。

```text
/design-skillware

想做一个多阶段 skill 流水线：需求 → 设计 → 任务 → 验收。
产物要落盘，断了能续跑；别只靠聊天说 done。
团队要能改模板，升级别把改动冲掉。
先 Cursor + Claude Code。
不做行情下单，不做 agent 工具/记忆深写，不做 CI 金丝雀拓扑。
```

（与 [design/simple_prompt.md](./design/simple_prompt.md) **A** 同级；定稿对照 [design/boss-pipeline-smoke.md](./design/boss-pipeline-smoke.md)。）

---

## 3. 事故复盘流水线

**何时：** 运维/SRE 域；强调时间线、影响面、动作项可检查。

```text
/design-skillware

设计「事故复盘」pipeline skillware（只设计）：
- 阶段大致：采集 → 时间线 → 根因假设 → 动作项 → 复盘审阅
- 产物按事故 ID 落盘；中断能续
- 缺时间线或动作项负责人时空不能标完成
- 团队可改复盘模板与审阅 rubric；升级保留
- Cursor + Claude；不要默认 host agents
- 不做自动改生产、不做 pager 集成深写
```

---

## 4. API / 设计评审流水线

**何时：** 接口或架构评审；要有可观察裁决，禁止作者自批质量。

```text
/design-skillware

设计「API 设计评审」skill 流水线：
- 阶段：草案 → 兼容性检查清单 → 风险 → 裁决（通过/附条件/打回）
- 产物落盘；「通过」必须有唯一裁决行，脚本能抓到缺裁决
- 质量结论要独立 verifier，作者不能自己 LGTM 完事
- 团队可覆盖检查清单模板
- 宿主 Cursor + Claude
- 不做代码生成实现、不做网关配置下发
```

---

## 5. 合规 / 安全检查清单 skill

**何时：** 清单 + 证据路径；怕「全勾了但没附件」。

```text
/design-skillware

做一个发布前安全/合规自检 skill 产品：
- 按检查项产出报告；每项要有证据路径或 N/A 理由
- 勾选齐全但证据目录空 → 脚本否决完成
- 检查项与严重级别表要团队可改（升级幸存）
- 先支持 Cursor；有 hooks 的宿主可加强
- 不做漏洞扫描引擎、不做渗透自动化
```

---

## 6. 团队 overlay 升级不丢

**何时：** 已有/将有 skill 包，痛点是 fork 改一行或 update 冲配置。

```text
/design-skillware

我们已有（或要做）可安装 skill 包，核心痛点：
- 各团队黑名单/模板不同，不想 fork 整包
- skills update 之后定制必须还在，产物也不能被 setup 删掉
- 禁止用「配置」关掉硬门禁
请按配置三分出定稿：安装态 / custom / 产物怎么分、resolve 谁读、Forbidden 列什么。
宿主先写 Cursor + Claude。不做 marketplace 平台。
```

主积木：`cn-sw-config-overlay` + packaging；仍走编排器以便写全三分与升级旅程。

---

## 7. 多宿主投影诚实缺口

**何时：** 明确要装两个 IDE/CLI，怕 README 假装能力对等。

```text
/design-skillware

同一套 pipeline skillware 要投影到 Cursor 和 Claude Code：
- 阶段产物 + 脚本门禁两边都要能跑
- Claude 若有 Stop/Write hooks 就用；Cursor 若弱，定稿必须写降级（脚本非零 + verifier），禁止假装 hooks 对等
- 更新流程：update → setup，别让用户手抄文件
请给出 Surface map + Host matrix + Packaging 合同。
```

---

## 8. 入口太长 / 路由乱

**何时：** 技能变多或编排器 SKILL 灌水；怕误触发和双路由器。

```text
/design-skillware

我们 pipeline 技能变多了，入口 SKILL 越写越长，还和宿主自带路由抢触发。
请设计：
- 入口 index-only + 按阶段加载 references
- description / catalog 怎么写正触发和近失负例
- 禁止双路由器 always-on
先定稿，不实现。对照 progressive-load 与 routing-catalog。
```

---

## 9. 何时升到平台

**何时：** 有人要「模块市场 / 一天平台」；需要可证伪信号，而不是默认 BMAD。

```text
/design-skillware

现在是一条投研/交付 pipeline，有人想第一天做成带模块市场的平台。
请按 scaling-evolution：什么信号才该抽共享核、上 setup/overlay/install_groups；
v1 仍建议停在哪一 rung；平台能力哪些 OOS。
不要输出 marketplace 实现方案。
```

---

## 10. 会议纪要 → 动作项

**何时：** 轻业务流水线；强调落盘与续跑，而不是「聊完即完」。

```text
/design-skillware

设计「会议纪要 → 动作项」skill 流水线：
- 阶段：纪要结构化 → 动作项抽取 → 负责人确认稿 → 可选审阅
- 产物按会议 ID 落盘；断点可续
- 无动作项或无负责人时不能完成抽取阶段
- 纪要模板团队可改；升级保留
- Cursor 为主
- 不做日历同步、不做自动建 Jira（可 OOS；有需求再开指针）
```

---

## 负例：不该用本 pack 的开口

这些应链到别的 pack / 工具，**不要**当 skillware 定稿主路径：

```text
# → 外部 skill-creator / 玩具脚手架
用 skill-creator 帮我生成一个 hello world SKILL.md 并安装

# → cn-agent-*
Agent 工具协议和记忆分层怎么设计

# → cn-ai-dev-*
鲜到家加满减券，高自治改代码到可提 PR

# → cn-delivery-*
设计金丝雀权重与自动回滚
```

---

## 与定稿 / 评测的关系

| 开口 | 典型定稿落点 |
|------|----------------|
| §2 通用 pipeline | [design/boss-pipeline-smoke.md](./design/boss-pipeline-smoke.md) |
| 投研重开口 | [design/simple_prompt.md](./design/simple_prompt.md) B → [design/a-share-individual-research.md](./design/a-share-individual-research.md) |
| 本页轻开口 | 新文件 `docs/design/<slug>.md`（设计后再落） |

评测触发语见 `meta/evals/trigger-evals.json`；本页偏**真人可粘贴**的需求级输入。
