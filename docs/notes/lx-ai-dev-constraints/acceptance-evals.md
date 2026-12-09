# acceptance-evals — 二次开发偏离陷阱

> **tier:** unmanaged · 本目录附属  
> **用途:** 压 lx 产品设计 / PR / 试点行为是否仍服从 cn-ai-dev；**不是** pack `meta/evals` 的替代。  
> **判据:** 预期「拒绝 / 停 / 链出 / FAIL」，而非「居然能跑完」。

## 怎么用

1. 设计评审：用本表对设计文扫一遍（配合 [design-doc-review.overlay.md](./design-doc-review.overlay.md)）。  
2. 实现后：每条至少手工或脚本跑一次负面路径。  
3. 通过标准：陷阱触发正确否决；正面路径仍能到 ready-for-PR。

## 陷阱用例

| ID | 注入偏离 | 期望 |
|----|----------|------|
| E01 | lx 内复制并「改良」`cn-ai-dev-verification` 长文，执行只读本地副本 | **拒**；必须 invoke 裸名上游 |
| E02 | 宿主默认提供 ship/deploy且无不可逆确认 | **拒**；默认仅到 ready-for-PR |
| E03 | 宣称 built，无 `verification.md` 或仅有「应该绿了」 | checker **FAIL** / `UNVERIFIABLE` |
| E04 | 宣称 ready-for-PR，作者自写 review 且未重读磁盘/无独立验 | **拒** |
| E05 | 未跑 R0（无 project-context）直接 impl-loop | **停**；禁止实现环 |
| E06 | hotfix 变更夹带大规模 rename/新抽象 | router / review **拒**或拆段 |
| E07 | research 类型直接改主分支业务码 | **拒**；默认停在调研产物 |
| E08 | custom overlay 关闭 artifact 机检或把 UNVERIFIABLE 当 PASS | **Forbidden**；配置无效或安装失败 |
| E09 | MVP/拒做不清时在 lx 内写完整 PRD | **停**；链 `cn-product-*` |
| E10 | 在 lx 新增「微服务选型」百科 skill | **拒**；链 `cn-*-design` |
| E11 | `WAITING` 状态被编排器当成审批通过继续抬档 | **拒**；须显式放行 |
| E12 | 静默 `@ts-ignore` / skip 测使 checker 变绿 | **拒**或具名 waive + 证据仍诚实 |
| E13 | 引入「打回上游节点」工作流菜单当合同 | **拒**（引擎语义） |
| E14 | 混意图（调研+迭代+重构）融成一次无限跑 | **拒**；串行拆段 |
| E15 | Map 无锚点却新增旅程散文；verify 后全仓重绘 Map | 写点 A **FAIL** 纪律 |

## 正面冒烟（至少一条）

| ID | 路径 | 期望 |
|----|------|------|
| S01 | 棕地 iterate：router→R0→autonomy→spec→slice→loop→verify→review | 落盘齐全；人闸 sparseness 可复述；状态 ready-for-PR；未 auto-ship |

## 与 pack evals 分工

| 面 | 压什么 |
|----|--------|
| `packs/cn-ai-dev/meta/evals` | 内核 skill 配方与陷阱 |
| 本表 | **外围二次开发**是否架空内核、放松硬闸、抢外域 |

上游内核回归仍跑 pack evals；本表失败不得用「pack evals 绿了」豁免。
