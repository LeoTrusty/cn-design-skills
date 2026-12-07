# Validate R6 — LoopForge 原料（已纠偏）

**PACK=cn-ai-dev**  
**Source:** `/Volumes/WD_BLACK/ai_workflow/LoopForge`  
**产品形态：** Multica 组织的 **可安装 skill 正文**（distill → 落地 → skill-evals），**不是** agent-loop / 工作台运行时。

## LoopForge 是什么

团队 Agent **交付工作台**（对话 + LOOP 引擎）。原料可用；引擎语义不可当 skill 合同抄。

## 纠偏结论（相对初版 ACCEPT）

你说得对：**「打回上游」是 agent-loop / LOOP 运行时**（节点图 rewind、Codex 类续跑），**不该**进 `cn-ai-dev-*`。  
初版把「人闸三动作 / rewind / script 节点类型」推过了 → **跑偏**。

| 主张 | 判定 | 说明 |
|------|------|------|
| 打回具名上游 / 分支 stale / 工作区不回滚 | **REJECT** | agent-loop |
| 人闸三动作菜单（放行/重跑本节点/打回） | **REJECT** | 同上；会话续跑已有 stop / retry / `NEEDS_CONTEXT` |
| `agent\|script\|human-gate` 节点类型表 | **REJECT** | 画布隐喻 |
| 条件路由 human、子 LOOP、沙箱 UI、多 CLI | **REJECT** | 工作台 |
| **三事实**：执行结束 ≠ 验证结果 ≠ 用户验收；验收不改写红测、≠ 已合入 | **ACCEPT** | 纯词表，适合 Multical skill |
| **`waiting` ≠ 审批门禁** | **ACCEPT 薄** | 状态语义 |
| 确定性检查 = 命令/产物引用（勿模型嘴绿） | **ACCEPT 薄 / 多半已有** | 强化 `verification`，勿抄「脚本节点」 |
| Isolate / author≠grader / ready-for-PR / flow-id / retry | **已有** | 勿再蒸 |
| 配方 promote 成可版本 LOOP | **REJECT** | 引擎；Status 一行即可 |

## Fork

去掉 LoopForge/Codex loop 专名后，仅「三事实 + waiting≠门禁」仍成立且不依赖 DAG → 才进 skill。

## 落盘（已做）

- `cn-ai-dev-verification`：三事实表 + 禁验收改写证据 + 命令/产物验  
- `cn-ai-dev-autonomy-contract`：`WAITING` ≠ 门禁；拒打回引擎语义  
- **未**新开 skill；**未**写人闸三动作/打回菜单  

## Multica

正文已落 → 若开 Multica evals 任务可触达断言；本轮未强制新 iteration。