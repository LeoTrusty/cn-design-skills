# cn-agent-skills

Agent 系统设计 pack（**server + local 共包**）。积木正文保持协议/记忆/权限/检索/通道/运行时通用；
`references/providers/server.md` 与 `providers/local.md` 映射托管多租户服务 vs
单机 CLI/IDE agent。

## 入口

- 编排：`skills/cn-agent-design`
- 命令：`commands/design-agent.md`
- 行为指南：`docs/GUIDE.md`
- 评测：`meta/evals/`（`run_checks.py`）

## 积木

| Skill | 类型 |
|-------|------|
| `cn-agent-requirements-scoping` | Method |
| `cn-agent-tool-protocol` | Component |
| `cn-agent-prompt-channels` | Component |
| `cn-agent-memory-context` | Component |
| `cn-agent-retrieval` | Component |
| `cn-agent-orchestration` | Component |
| `cn-agent-run-lifecycle` | Component |
| `cn-agent-typed-judgment` | Component |
| `cn-agent-permissions-sandbox` | Component |
| `cn-agent-observability-evals` | Component |
| `cn-agent-runtime-cost` | Component |
| `cn-agent-scaling-evolution` | Method |
| `cn-agent-architecture-diagram` | Method |
