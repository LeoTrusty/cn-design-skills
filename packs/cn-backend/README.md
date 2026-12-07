# cn-backend-skills

后端 / 分布式系统设计 pack。正文写**公共力**；云厂商映射在 `references/providers/`（`generic` + `aws` / `azure` / `gcp`，部分积木含 Temporal 等）。

**设计理念（数量级与失败模式 / 高并发）：** [docs/philosophy.md](./docs/philosophy.md)。面试长文见 [docs/GUIDE.md](./docs/GUIDE.md)。

迁入自平级仓库 `system-design-skills`，按本家族规范全部重命名为 `cn-backend-*`。

## Install

```bash
npx skills add .
# or from family root:
npx skills add ./packs/cn-backend
claude --plugin-dir ./packs/cn-backend
```

## Entry

- Skill: `cn-backend-design`
- Command: `/design-backend`
- Agent: `cn-backend-orchestrator`

## Building blocks

| Layer | Skills |
|-------|--------|
| L0 Frame | `cn-backend-requirements-scoping` · `cn-backend-back-of-the-envelope` |
| L1 Edge | `cn-backend-dns` · `cn-backend-load-balancing` · `cn-backend-content-delivery` |
| L2 Services | `cn-backend-api-design` · `cn-backend-service-decomposition` |
| L3 State | `cn-backend-data-storage` · `cn-backend-caching` · `cn-backend-blob-store` · `cn-backend-sequencer` · `cn-backend-sharded-counters` · `cn-backend-distributed-search` |
| L4 Async | `cn-backend-messaging-streaming` · `cn-backend-task-scheduling` |
| L5 Correctness | `cn-backend-consistency-coordination` |
| L6 Ops | `cn-backend-resilience-failure` · `cn-backend-observability` · `cn-backend-distributed-logging` |
| L7 Growth | `cn-backend-scaling-evolution` |
| Render | `cn-backend-architecture-diagram` |

## Ownership vs other packs

- 服务端 API 契约 / 分解 / 存储 / 缓存 / 消息 / 一致性 / 韧性 → 本包深写
- 客户端接口交互层 / BFF 塑形 → `cn-fe-data-fetching` / `cn-mobile-networking`（链接，不复制）
- Agent 工具协议 / 记忆 / 权限 → `cn-agent-*`

详见 `meta/OWNERSHIP.pack.md` 与家族 `meta/OWNERSHIP.md`。

## Evals

```bash
python3 packs/cn-backend/meta/evals/run_checks.py
```
