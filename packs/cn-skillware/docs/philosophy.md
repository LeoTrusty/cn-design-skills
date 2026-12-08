# cn-skillware 设计理念：可安装、可配置、脚本优先

> 不是玩具级的一篇 `SKILL.md`，而是对标 ECC / boss / BMAD 量级的 **Skill 产品壳**：能安装、能被团队改配置、能用脚本否决「假完成」。  
> 积木地图与操作步骤见 [GUIDE.md](./GUIDE.md)；本文件只讲 **为什么这样设计、靠什么机制成立**。

---

## 1. 一句话定位

**像设计 Web/App 一样设计 skill 产品：运行时表面、确定性门禁、产物真相源、配置分层、打包宿主——LLM 负责判断，脚本负责否决。**

它 **不是**：

| 容易混成 | 实际归属 |
|----------|----------|
| Anthropic `skill-creator` 冷启动脚手架 | 单文件 demo；本 pack **不**走这条主路径 |
| 本仓 distill / 维护协议 | 给维护者用，不是给用户装的产品 |
| `cn-agent` | Agent **应用内**工具 / 记忆 / 沙箱 |
| `cn-ai-dev` | 用 Agent **改业务代码**的工作流 |
| `cn-delivery` | CI 平台拓扑、金丝雀、IaC |

产出是 **系统设计定稿**（表面 / 门禁表 / 产物 DAG / 配置三分 / 宿主矩阵），不是一篇投教长文。

---

## 2. 为什么「一篇 SKILL.md」不够

玩具级 skill 通常停在：提示词很长、聊天里说 done、配置写死在正文、升级就覆盖用户改动、只在一个宿主上「能跑」。

生产级要同时成立五件事：

1. **可安装** — 有表面（skills / commands / scripts / hooks）、有版本、有多宿主投影  
2. **可配置** — 团队改路径/模板/黑名单 **不必 fork**；升级不吞 custom  
3. **脚本优先** — 存在性、schema、占位符、必填章节能被脚本或 hook **否决**  
4. **产物可断点** — 多阶段落盘、摘要在首节、升级不 wipe 产物  
5. **可验证** — Tier1 结构 → Tier2 近失 → Tier3 行为；作者不自审  

缺任一件，就还是提示词包，不是产品。

---

## 3. 核心机制

### 3.1 脚本优先：机器能判的，脚本必须能否决

规则在 `cn-sw-determinism-boundary`：

> 若存在性 / schema / 路径 / 占位符就能判定，**脚本或 hook 必须能否决**。LLM 做判断，不单独认证「完成」。聊天里的 done 不是可观察事实。

完成阶梯只往上爬到需要的那一档，不要一上来让模型重读全文：

1. 路径存在且非空  
2. 没有模板残留（`{{…}}`、TBD）  
3. 章节形状（首节是摘要、有拒做标题等）  
4. 类型化模式（GWT、唯一裁决行）  
5. 再往上要「品味 / 是否可测」→ **独立 verifier**，不再加正则  

模型会忽略非零退出码时，门禁要挂在 **hook（Stop / Write）** 上，而不是只靠「请你记得跑脚本」。

| 完成声称 | 谁否决 |
|----------|--------|
| 阶段产物齐了 | script checker（exit 1；用法错误 exit 2，不当软通过） |
| 质量过关 | checker 绿之后的 verifier 或人 |
| 可以继续下一阶段 | 编排（绿 + retry 未超帽） |
| 已发布 | 人 / `cn-delivery-*`（本 pack 不深写 CI 拓扑） |

### 3.2 可配置：目录三分，键即兼容承诺

`cn-sw-config-overlay` 把「能改什么」和「升级会不会毁」拆开。禁止把安装态、用户覆盖、工作产物糊成一棵会被 update 覆盖的树。

| 层 | 例子 | 升级时 |
|----|------|--------|
| 0 出厂 | skill 树、默认 customize | 可被更新覆盖 |
| 1 安装态 | `_runtime/config.toml`、安装脚本 | 可重建；迁移用户答案 |
| 2 Overlay | `_runtime/custom/`、`.user.toml` | **必须幸存** |
| 3 产物 | `_output/`、`.pipe/<feature>/` | 归 artifact-truth；**禁止 wipe** |

一个配置键要同时满足：跨团队真的会变、是 skill **消费的输入**（路径/模板/常驻事实）、藏起来就会逼人 fork。布尔功能开关尽量少——那常常是还没做完的设计。

解析走 **一个 resolve 脚本**；skill 正文不手写合并 TOML。overlay **不能**关掉 blacklist / require-high 这类硬闸。

### 3.3 产物真相源 ≠ 配置

`cn-sw-artifact-truth` 管工作产物：产物根、DAG、摘要首节、checkpoint。配置说「怎么跑」，产物说「跑出了什么」。升级、换宿主、断点续跑都以磁盘产物为准，不以聊天记录为准。

### 3.4 入口短，按需加载

`cn-sw-progressive-load` + `cn-sw-routing-catalog`：入口只做索引与触发；长参考按阶段再读。禁止双路由器 always-on。上下文膨胀和路由碰撞，是这个量级产品的主要失败模式，和「假完成」并列。

### 3.5 不自审

`cn-sw-authority-review`：作者 ≠ 唯一打分人。结构 checker 绿了之后，质量交给独立 verifier 或人闸。人格 / host `agents/` **默认不要**；只有编排或权威审阅确有理由才引入，投影细节归 `cn-sw-host-adapter`。

### 3.6 宿主诚实

`cn-sw-host-adapter` + `cn-sw-packaging-release`：Cursor / Claude 等投影写成矩阵。某宿主没有 hooks，就标明缺口，**不**声称与另一宿主的 Stop 门禁对等。VERSION 有单一真源；更新走 update→setup，不靠用户手抄文件。

### 3.7 形状先于百科

`cn-sw-requirements-scoping` 先定产品主类：**单 skill / pipeline / 平台**，加上失败代价和具名不做。`cn-sw-scaling-evolution` 只用可证伪信号决定何时抽共享核、何时上平台——不在第一天写成平台百科。

---

## 4. 定稿里必须能指出来的六块

编排器 `cn-skillware-design` 的合同要求组合出：

1. **Surface map** — skills / commands / hooks / scripts（agents 非默认）  
2. **Determinism table** — 每条「完成」声称 → 可观察物 → 否决者  
3. **Artifact DAG / schema** — 产物根与断点  
4. **Config overlay 三分** — 出厂 / 安装态 / custom，与产物分开  
5. **Verification tiers** — 进 CI 的是哪几档  
6. **Host matrix** — 各宿主有什么、缺什么  

旅程按 **install → run → upgrade**，并写出 empty / error / deny。最弱点优先看：假完成、路由碰撞、上下文膨胀、自审、宿主漂移。

---

## 5. docs 怎么分工（本目录该怎么写）

理念与操作分开，避免再堆一篇「什么都有」的长文。

| 文件 | 写什么 | 不写什么 |
|------|--------|----------|
| **本文件 `philosophy.md`** | 为何脚本优先、为何可配置、和玩具级的差别 | 逐步安装命令、每个积木的字段表 |
| [architecture.md](./architecture.md) | pack 用法/文档分层总图；输入≠定稿 | 某产品 Surface 细节 |
| [scenarios.md](./scenarios.md) | **调用说明书**：轻开口可粘贴块 | 定稿六块全文 |
| [GUIDE.md](./GUIDE.md) | 入口、最小路径、失败信号、文档地图 | 重复理念长文 |
| [guide/features.md](./guide/features.md) | 何时点哪块 `cn-sw-*` | 把 SKILL.md 全文抄进来 |
| [guide/config-overlay.md](./guide/config-overlay.md) | 三分目录、custom 幸存、Forbidden | 产物 DAG 细节 |
| [guide/from-design-to-mvp.md](./guide/from-design-to-mvp.md) | 定稿 → 可跑包怎么落地 | 新的架构决策 |
| [guide/advanced.md](./guide/advanced.md) | continuum、宿主差、Tier 进阶 | 入门定义 |
| `docs/design/` | 某产品的定稿 SoT（六块都要能指到） | 日常轻开口集（已迁 scenarios） |
| `docs/distill/` | 维护者校验 | 用户用法 |

写一份新定稿时：先有失败代价和 OOS，再填六块；脚本门禁和配置三分写具体路径与否决条件，不写「请模型自行检查」。细节以各 `skills/cn-sw-*/SKILL.md` 为准，指南只做地图。

---

## 6. 和相邻 pack 怎么接

- 需要 Agent **应用内**工具协议 / 记忆 / 沙箱 → 链 `cn-agent-*`，不在 skill 壳里复制百科  
- 需要改 **业务代码** 的实现环 → 链 `cn-ai-dev-*`  
- 需要流水线拓扑 / 金丝雀 / 回滚 → 链 `cn-delivery-*`  
- 定稿合同审阅 → `cn-design-doc-review` + 本 pack overlay  

落地样例：[simples/ashare-research](../../../simples/ashare-research/)。

---

## 7. 收束

**生产级 = 可安装的表面 × 脚本能否决的完成条件 × 升级幸存的配置 × 不与配置混淆的产物 × 诚实的宿主矩阵。**  
只加长提示词、或让模型口头宣布完成，都不算本 pack 的设计成功。
