# 特性 · 积木能力地图

> 骨架文档。细节以各 `skills/cn-sw-*/SKILL.md` 为准；本页只做「何时点哪块」。

## 编排入口

| Skill | 你在解决… |
|-------|-----------|
| `cn-skillware-design` | 整包定稿环：澄清→量化→组合→权衡→压测→转向 |
| `cn-sw-requirements-scoping` | 单 skill / pipeline / 平台？失败代价？OOS？ |
| `cn-sw-scaling-evolution` | 何时从 pipeline 抽共享核 / 上平台（可证伪信号） |

## 运行时与确定性

| Skill | 你在解决… |
|-------|-----------|
| `cn-sw-runtime-surface` | skills / commands / scripts / hooks / bin；默认不含 host `agents/` |
| `cn-sw-determinism-boundary` | 什么必须脚本否决 vs 什么留给 LLM/verifier |
| `cn-sw-orchestration` | 阶段 DAG、stage-stop、continue、retry cap、resume |
| `cn-sw-authority-review` | 不自审；独立 verifier；人闸 |

## 磁盘真相

| Skill | 你在解决… |
|-------|-----------|
| `cn-sw-artifact-truth` | 产物根、DAG、摘要首节、checkpoint；升级不 wipe |
| `cn-sw-config-overlay` | 安装态 + custom overlay；键即兼容承诺 → 见 [config-overlay.md](./config-overlay.md) |
| `cn-sw-progressive-load` | 入口 index-only；references 按阶段加载 |

## 路由、验证、发布

| Skill | 你在解决… |
|-------|-----------|
| `cn-sw-routing-catalog` | description 触发、近失负例、禁双路由器 always-on |
| `cn-sw-verification-stack` | Tier1 结构 / Tier2 近失 / Tier3 行为陷阱 |
| `cn-sw-packaging-release` | VERSION SoT、update→setup、分发渠 |
| `cn-sw-host-adapter` | Cursor / Claude 投影；hooks 缺口诚实标注 |
| `cn-sw-architecture-diagram` | 表面 / 门禁 / 磁盘三分图 |

## 能力对照（产品语言）

| 用户想要的 | 主要积木 |
|------------|----------|
| 多阶段流水线 + 默认定点停 | orchestration + artifact-truth |
| 假完成可脚本否决 | determinism + verification-stack |
| 团队黑名单/模板升级不丢 | config-overlay |
| 入口不灌百科 | progressive-load + routing-catalog |
| 多宿主可装 | packaging-release + host-adapter |

## TODO（骨架待补）

- [ ] 每块一行「最小设计输出物」表
- [ ] 与 `meta/evals` 正负触发用例交叉链接
