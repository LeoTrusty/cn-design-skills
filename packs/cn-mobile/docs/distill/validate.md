# Validate（三件事收尾）

> 协议：`meta/skill-distill/SKILL.md`。用户已要求「直接落地」——仍须 Validate；博客/面试文是原料不是权威。

## 自动 TEMP-ACCEPT 质量

`claims-*.jsonl` 中约 149 条 TEMP-ACCEPT **噪声极大**（路由错、百科、薪资软文）。**未整表盲写正文**。改为人工 Validate 后落地下方 ACCEPT 行；其余标 EVAL-ONLY / REJECT。

## Landed ACCEPT（本轮写入正文 / deep-dive）

| Claim（决策句） | Route | Strength | Landing |
|-----------------|-------|----------|---------|
| Shell/Tab 不得拥有 feature 业务 fetch | `screen-composition` | 默认 | SKILL stress + deep-dive |
| 组件化切在 Button 粒度 = 包不是 island | `screen-composition` (+ scaling) | 默认 | SKILL stress; scaling pitfalls |
| 模块化/组件化先讲 change-rate 再爬 ladder | `scaling-evolution` | 默认 | pitfalls |
| 长辈模式/大字皮肤 ≠ SR 无障碍完成 | `a11y` | 默认 | SKILL stress/don't + deep-dive |
| Virtual list 应用 data-index 而非 window index | `a11y` (+ runtime-perf) | 可选 | SKILL stress + deep-dive |
| Store 灰度 % 需与 in-app kill 组合 | `feature-flags` | 默认 | SKILL stress + deep-dive |
| 灰度≠AB≠金丝雀 — 先定 flag class | `feature-flags` | 默认 | SKILL stress + deep-dive |
| Binary lag：100% 流量 ≠ 全量二进制 | `feature-flags` | 默认 | deep-dive（原有强化） |
| Flags ≠ authz | `feature-flags` / `security` | 默认 | 已有；deep-dive 重申 |
| Offline-first 须声明 class（read vs outbox vs multi-writer） | `offline-sync` | 默认 | SKILL stress |
| Pending ≠ confirmed（出站未 ACK） | `error-ux` / `offline-sync` | 默认 | 已有；error-ux 强化归属 |
| Empty≠error≠offline≠permission | `error-ux` | 默认 | SKILL stress |
| 勿承诺违反 OEM 的“后台永活” | `app-lifecycle` | 默认 | SKILL stress |
| God store 迁移须先撤出 remote DTO | `client-state` | 可选 | SKILL stress |
| Disk cache 须 age + resume SWR | `remote-state` | 默认 | 已有（未重复堆砌） |
| GET 实体勿进 client store | `client-state` / `remote-state` | 默认 | 已有 |

## Providers（rn / flutter / kmp）

Component skills 均已具备 `generic` + `rn` + `flutter` + `kmp`（方法/orchestrator 除外）。Stub `_Fill quotas…_` 已清除。映射仅为 well-known 官方/惯用 API，**不改 generic 默认**。

关键组件（networking / runtime-perf / security / navigation / app-lifecycle / hybrid）provider 已补 **「平台特有压力」** 表（Android / iOS / KMP·CMP / Hybrid 相关行）。

## Deep-dive 加厚

| Skill | 更新要点 |
|-------|----------|
| `cn-mobile-a11y` | SR 脚本、focus 表、virtualization、长辈模式陷阱 |
| `cn-mobile-feature-flags` | binary lag、store vs in-app、offline eval、灰度用语 |
| `cn-mobile-screen-composition` | 组件化 vs 模块化、shell fetch 禁令、REJECT trivia |
| `cn-mobile-networking` | BFF 聚合/塑形选项 + god-BFF 压力（对齐 FE data-fetching） |
| `cn-mobile-hybrid-webview` | **新建**；native vs WV vs island vs system browser；allowlist/bridge/pool |
| `cn-mobile-requirements-scoping` | 交付形态矩阵：纯原生 / Hybrid / RN·Flutter / KMP / CMP |

## Ownership / evals

- `meta/OWNERSHIP.pack.md` + 跨包 `meta/OWNERSHIP.md` 已挂 hybrid + BFF 镜像说明
- `cn-mobile-design` 路由索引含 hybrid
- `meta/evals`：trigger（BFF + hybrid）+ `hybrid-webview-trust` 习题；`run_checks` COMPONENT/OWNERSHIP 含 hybrid

## 检索规模（不变）

| 轮次 | 深读页 |
|------|--------|
| r1+r2 | **280** |

## 仍可后续

- Provider 可对照官方文档再加限额数字（仍禁止编造）
- 噪声 claim 池不必再导入；新蒸馏应提高抽取启发式
- 未要求则不 git commit
