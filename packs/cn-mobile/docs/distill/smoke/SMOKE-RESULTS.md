# cn-mobile 冒烟结果（2026-12-06）

## 题目

| ID | 题 | 文档 |
|----|----|------|
| A | 离线优先笔记（多设备） | `docs/design/smoke-offline-notes.md` |
| B | 消费级 Feed（冷启/导航/状态） | `docs/design/smoke-consumer-feed.md` |

## 合同检查

| 检查项 | A | B |
|--------|---|---|
| Skill-tagged headings | PASS | PASS |
| Decision 表 | PASS | PASS |
| Weakest point | PASS | PASS |
| Skills composed 列表 | PASS | PASS |
| 状态三件套边界（client/remote/outbox） | PASS（A 全开；B 正确停在 read-cache） | PASS |
| Shell 不 fetch | PASS | PASS |
| Flags≠authz / 远程不进 client store | PASS（点到） | PASS |

## 路由是否顺

- 典型序列 scoping → budget → nav+composition → state → net/offline → lifecycle/error… **可执行**。
- A 正确拉起 `offline-sync`；B 正确 **不** 升 outbox（YAGNI）——说明 When NOT 边界可用。
- `remote-state` 与 `client-state` 拆分后，面试「要不要塞进全局 store」有明确落点。

## 发现的缺口（小，非阻断）

1. **冒烟文档未自动进 evals** — 建议把 A/B 缩成 `meta/evals` 决策用例（offline class 选择、feed 不做 outbox）。
2. **a11y / security 在题面未强调时容易漏** — orchestrator 序列第 6–7 步是「as budgets / when appear」；冒烟里靠自觉点了底线。可考虑在 design 的 Answer contract 加一句 optional checklist：「critical journey SR？token 存储？」作为 weakest 扫描提示（可选增强，非必须改默认）。
3. **Provider 未在冒烟中点名栈** — 符合「先 generic」；若面试官点 RN/Flutter，再读 provider 路径通。

## 结论

Pack **可用来 compose 真题**；scaffold 时代「空表无法答题」问题已消失。优先后续：把 A/B 固化为 evals，再 commit。
