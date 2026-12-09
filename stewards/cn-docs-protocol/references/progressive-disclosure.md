# Progressive disclosure

目标：开场上下文 **只付 standing + 触达 index**；细节按改动类型 / 意图再付。  
成功 = 注意力预算留给当前任务——不是「文档覆盖率」。

## 默认交付模型（五层 · 默认）

比「必读 / 按需」两分更完整；自上而下付费：

| 层 | 是什么 | 默认何时进窗 |
|----|--------|----------------|
| **0 机械硬闸** | hooks / CI / lint / `promote_requires_human` / 脚本否决 | **不靠散文记得读**；路由失败仍须拦住 |
| **1 瘦 standing** | 跨任务不变量 + 「何时读下一层」短链 | 每会话 R0 |
| **2 路由索引** | Map / READ-MAP /（若有）skill `description` / beachhead **read when** | 每会话或任务开头（短） |
| **3 命中正文** | Changing→Read 命中的 protocol / 插件公开调用面 / 单模块正文 | 仅本轮相关 |
| **4 外链附录** | artifact 定稿、长 reference、distill、例子 | **正文点名路径**才开；禁预灌 |

宿主侧 compaction / 清旧 tool 结果：**不属本 steward 正文**（链平台能力即可）。

JIT：层 2 只留轻量标识（路径、查询、read when）；层 3/4 用读文件 / 搜索在要用时再取——与「预载百科」相对。

## Standing 准入（与 `tiers` 对齐）

写入 / 保留在 standing 仅当**同时**：

1. Agent **不读就会做错行为**（同升格条件 1）。  
2. **不能**仅靠测试 / schema / CI / hooks **单独**拦住（同条件 2）→ 否则优先 `automate`，散文不进 standing。  
3. 条文保持 **1–3 行 + 链到 home**；细则在 protocol / pack 公开面。

「重要」「以后可能用到」「方便全面」→ **不是** standing 理由。

### 多文件 standing（何时拆）

`standing_paths` 默认单文件即可。**拆**（如 `AGENTS.md` + `CONSTRAINTS.md`）仅当同时：

1. 两组条文的 **消费时机或读者** 明显不同（例：质量闸 vs 工具/布局边界）；且  
2. 合并后单文件已难扫，或拆开后每文件仍能保持 **短条 + 链**。

| 可以 | 不可以 |
|------|--------|
| 第二路径仍全部过 standing 准入 | 把 onboarding / runbook / ADR 正文塞进第二「站立」文件 |
| 数组第二项与第一项同进 R0 | 用多文件绕过预算（总量仍算 standing 预算） |
| Map 一行指针说明「约束在 CONSTRAINTS」 | 拆出第三、第四站立文件「以后好找」 |

## 默认层级（披露粒度）

1. **Standing** — 硬规矩 + 索引指针（每条短、可链）。  
2. **Protocol** — 边界合同；例子与长表下沉或链到 pack 公开面。  
3. **按需** — 按 `changing-read`（先定 Changing/意图/脏层）打开；**禁止**开场灌 artifact / unmanaged / distill / 全 `protocol_roots`。  
4. **一层 references** — 编排 SKILL 直链扁文件；禁止「再进 references 子目录才找到政策」。  
5. **Artifact** — 若下游必须读：摘要首节；仍 **非** standing。

## 披露预算（与 budgets 咬合）

| 层 | 默认进 R0？ |
|----|-------------|
| standing | 是 |
| 触达 Map 行（含 read when） | 是（有 beachhead 时） |
| 相关 protocol / pack 公开面 | 仅 Changing→Read 命中 |
| artifact / unmanaged / distill | 否 |

## Don't

- 在 standing 内嵌整页教程「以免点开」。  
- 用「模型会自己去读」当借口把必读合同藏进 unmanaged。  
- 深树 references 或 SKILL 内联大段政策（违反 index-only）。  
- 把渐进披露做成配置布尔「enable_progressive」——**本页即政策**，不设开关。  
- 把不可错安全/预算 Forbidden **只**放在按需页且无 CI/hooks 兜底。  
- 为「用 / 改」建平行 `docs/read` 与 `docs/write` 双树（改 Changing 表意图列）。  
- 在 standing 粘贴全术语表（词条 home 在 protocol；规矩见 `term-canon`）。
