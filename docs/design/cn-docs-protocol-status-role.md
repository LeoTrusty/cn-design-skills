# cn-docs-protocol · STATUS（Status）角色说明

> **tier:** artifact（仓级阶段定稿；**非** standing / protocol；默认不进 R0）  
> **owner surface:** 路径 / tier → `cn-docs-protocol`；写什么 / 何时写 → `cn-ai-dev-project-context`（写点 B）  
> **配置键:** `index.status`（本仓 = `STATUS.md`）  
> **日期:** 2026-12-10

## 结论

`STATUS.md` 是 **index** 层的「现在卡在哪」白板，给下一会话 / Agent 看 **当前进行态**。  
**不是**成就墙、落盘流水、或 Historical changelog。空表（仅表头）= 健康。

## 四角色对照（勿混）

| 角色 | 典型文件 | 管什么 | 不放 |
|------|----------|--------|------|
| Constitution | `AGENTS.md` / CONSTRAINTS | 跨会话仍真的短命令 | 路线图、长文 |
| Map | `docs/MAP.md` | 旅程 × Surface × 锚点 | 全树游、手抄 API |
| **Status** | `STATUS.md`（或 ticket 头） | **当前** slice、开放风险、blocker | **历史 changelog** |
| History | ADR 索引 | 难逆 why 的链接 | 把 ADR 正文贴进 Status |

真源：`packs/cn-ai-dev/skills/cn-ai-dev-project-context/SKILL.md` · Doc roles。  
路径闸：`.steward/docs.toml` · `index.status`；分层归 `cn-docs-protocol`。

## 何时写

| 信号 | 写 Status | 跳过 |
|------|-----------|------|
| 健康 / blocker / 删除区 / 未关闭分歧 | 是（写点 **B** 常见） | — |
| 审阅 PASS 后刷新「当前片 / 风险」 | 是 | 把实现游记写满 |
| 难逆决策 | **不**用 Status 当正文 → ADR（有则 `decision_root`） | changelog 冒充 ADR |
| 仅「某 artifact / 文件已落盘」 | **否**（文件自身即出处） | 当成就记一笔 |
| 升格 protocol/standing | **否**（写点 B ≠ promote） | 静默升格 |

临时、本周才真的事实 → Status 或 ticket；**跨会话仍真的行为边界** → 才考虑 protocol/standing（升格四条件 + 人闸）。

## 何时清

| 情况 | 动作 |
|------|------|
| slice 做完 / 风险关掉 / blocker 解除 | **删或改写该行**，只留仍为「现在」的项 |
| 临时分歧已对齐，或已升 ADR | 从 Status 拿掉 |
| 「某文件已存在」类流水 | **本来就不该进**；发现即删 |
| 无开放项 | 保留骨架表头即可；**空 = 健康** |

禁止把 Status 养成长 changelog 再「归档」——该进 History/ADR 或根本不记。

## 与本仓误用对照

| 误用 | 正确 |
|------|------|
| ingest 落盘后往 Status 记「××.md 已产出」 | artifact 住 `docs/design/`；Status 不记 |
| 把 Status 当发布说明 | → unmanaged / 发布系统 |
| 开场把 Status 当百科灌完 | R0 只扫 **开放**行；无开放项可几乎不读 |

## 负空间

- Map 字段细则、R0–R5 状态机 → `cn-ai-dev-*`  
- 升格 / 预算 / promote → `cn-docs-protocol`；本页不扩新 tier  
- 本页保持 **artifact**；升 protocol 须四条件 + 人闸  

## 下一步（按意图）

| 意图 | 去哪 |
|------|------|
| 改当前片 / 风险行 | 直接改 `STATUS.md`；只留 live 项 |
| 难逆 why | `cn-ai-dev-decision-docs` +（可选）`decision_root` |
| 文档类型是否够用 | `docs/design/cn-docs-protocol-dev-flow-doc-types.md` |
