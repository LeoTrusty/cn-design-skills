# 生产级差距：五仓对照 × cn-ai-dev 缺口

> **tier:** unmanaged · 本目录附属  
> **依据:** 本地源码扫读（见 [ai-programming-skills-sources.md](../ai-programming-skills-sources.md)）+ `landing-roadmap` / provenance；**非**上游 API 保证。本地可能落后于 GitHub。

## 结论

进度看 **磁盘产物 + 命令 exit**，不看聊天自称——五仓生产感都来自这里。  
`cn-ai-dev` 已把原则写进 skill；缺的是把原则变成 **固定路径、可跑脚本、分阶段入口、可拷瘦壳**。

## 五仓怎么做（二次开发抓手）

| 参考 | 生产级抓手 | 可借鉴 | 勿照搬 |
|------|------------|--------|--------|
| **boss-skill** | 阶段命令 → 写死产物；`.boss/<feature>/`；`check-artifacts.mjs` + **独立 verifier**；作者不自评；`--continue` / `--stop-after` | 产物驱动、机检、独立验、阶段停 | 九角色全栈（抢 product/FE/BE/delivery） |
| **agent-skills** | `/spec→plan→build→test→review→ship`；hooks + quality-gate；artifact 路径 CI 对齐；`/build auto` 一闸后连跑 | 生命周期命令、路径机检、自治档位 | 默认 ship 到生产；域百科塞进 ai-dev |
| **rstack** | worktree 隔离；`evidence.py` 真脚本；greploop **有界**循环；AGENTS 工作流可拷进业务仓 | isolate、证据脚本、停条件 | 绑死 Greptile / 单一 review bot |
| **arcforge** | `using-forge` 路由；Think/Review/Change/Verify；Output Contract / Stop Conditions；Change 无 Verify 不得完 | 模式切分、停条件、证据标签 | 把后端架构语料搬进 ai-dev |
| **BMAD-METHOD** | Chief of Staff；快车道 / 全深度；`_bmad/custom/` 升级幸存；模块安装器 | 自适应深度、配置三分（对齐 skillware P2） | 先做大安装器 / 平台 UI |

### 共性清单（落地验收时可打勾）

- [ ] 每阶段有 **约定路径上的文件**，进度以落盘为准  
- [ ] 脚本能判的交给脚本；其余独立验方 + 引用证据  
- [ ] 作者 ≠ 打分人（至少「重读磁盘再判」，最好子 agent）  
- [ ] 人闸稀疏：开场 / 歧义 AC / 不可逆 / 验收；中间可逆连跑  
- [ ] 失败有重试帽；不可静默降 CONSTRAINTS  
- [ ] Plan ≠ evidence；不可跑的标 `UNVERIFIABLE`，不得当 PASS  

## cn-ai-dev 现状 vs 缺口

### 已有（内核合同，少改百科）

| 块 | 落点 |
|----|------|
| 积木链 | `change-router` → `project-context` / `autonomy` → `impl-spec` → `slice` → `impl-loop` → `verification` → `code-review` … |
| 可跟踪 | provenance：citation · Map `flow-id`+锚点 · R0–R5 / 写点 A/B/C · heading 归属 |
| 文档层 | docs-protocol tiers 够用；开发缺口是写点纪律，不是新物种 |
| 宿主薄入口 | `/design-ai-dev` + `cn-ai-dev-orchestrator`（仅编排，非全生命周期命令矩阵） |

### 缺口（= landing-roadmap 外围）

| 层 | 现状 | 生产参考有什么 |
|----|------|----------------|
| 仓库瘦壳 | bootstrap **描述**要种什么；无可一键拷的模板仓 | AGENTS / CONSTRAINTS / Map / Status 种子 |
| 变更轮次产物根 | 无固定 feature / change 目录 | `.boss/<f>/` 或 `SPEC`+`tasks/` |
| 机检脚本 | pack 内几乎无（evals 压 distill 陷阱） | check-artifacts / quality-gate / evidence |
| 宿主命令矩阵 | 单入口 | 分阶段 slash + continue/stop |
| 试点与度量 | 无 simples / 外挂试点仓 | 端到端故事 + 人闸/返工计数 |
| 链出插座 | scenarios 文字说明 | handoff 字段进 Map/规格的薄模板 |

## 与 roadmap 优先级对齐

| 优先级 | 外围件 | 二次开发时先做 |
|--------|--------|----------------|
| **P0** | 瘦壳 + 开场模板 + 契约 SoT 约定 | 种子文件 + 本轮 artifact 根 |
| **P1** | 何时停、链谁、handoff 进 Map/规格 | 停条件表 + 薄字段，不复制域 SKILL |
| **P2** | skillware 可安装壳 / 脚本否决假完成 | 有试点绿后再上 |
| **P3** | simples + 人闸/UNVERIFIABLE/漂移度量 | 至少一条 iterate → ready-for-PR 可复述 |

成功标准（现场，摘自 landing-roadmap）：中间实现环可连续跑；声称 built 有命令/产物；未装域能力靠链出；至少一条路径可复述到 ready-for-PR。
