# cn-frontend-skills

Web 前端设计 pack。正文写**公共力**；平台映射现阶段仅 **React**（`providers/react.md`）。

**设计理念（预算逼架构 / 性能）：** [docs/philosophy.md](./docs/philosophy.md)。失败信号见 [docs/GUIDE.md](./docs/GUIDE.md)。

## Install

```bash
npx skills add .
# or from family root:
npx skills add ./packs/cn-frontend
claude --plugin-dir ./packs/cn-frontend
```

## Entry

- Skill: `cn-frontend-design`
- Command: `/design-frontend`
- Agent: `cn-frontend-orchestrator`

## Building blocks

| Skill | Role |
|-------|------|
| `cn-frontend-design` | Orchestrator |
| `cn-fe-requirements-scoping` | Method |
| `cn-fe-ux-budget` | Method / budgets |
| `cn-fe-routing` | Component |
| `cn-fe-view-composition` | Component |
| `cn-fe-client-state` | Component（mobile mirrors） |
| `cn-fe-server-state` | Component |
| `cn-fe-data-fetching` | Component |
| `cn-fe-rendering-perf` | Component（mobile runtime-perf mirrors） |
| `cn-fe-error-ux` | Component |
| `cn-fe-scaling-evolution` | Method |
| `cn-fe-architecture-diagram` | Render |
