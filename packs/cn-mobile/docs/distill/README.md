# cn-mobile distill scratch

本目录存放外部面试/架构材料的抓取与 triage 中间产物（非 skill 正文）。

| 文件 | 来源 |
|------|------|
| `sources-en.md` / `claims-en.jsonl` | 英文面试与指南 |
| `sources-zh.md` / `claims-zh.jsonl` | 知乎/掘金/牛客等 |
| `sources-github.md` / `claims-github.jsonl` | GitHub |
| `sources-arch.md` / `claims-arch.jsonl` | 系统设计/大厂实践 |
| `visited-urls.md` | 实际打开的内容页清单 |
| `_harvested-links.jsonl` / `_harvested-links-r2.jsonl` | SERP 去重链接池 |
| `_visit-queue.jsonl` / `_visit-queue-r2.jsonl` | 入队 URL |
| `_page-excerpts.jsonl` | 页面摘录原文（原料；含 `round:2`） |
| `validate.md` | 审查结论 + ACCEPT/REJECT 策略 |

协议：`meta/skill-distill/SKILL.md`。博客/面试文是原料不是权威。

## 检索摘要

| 轮次 | SERP | 深读 | Session |
|------|------|------|---------|
| r1 广搜 | 54 | 200 | `cn-mobile-interview-distill` |
| r2 定向（a11y/灰度/组件化/生命周期/outbox） | 20 | 80 | `cn-mobile-distill-r2` |
| **合计** | **74** | **280** | 并发 ≤10 |

## 正文侧（同轮完成）

原有 scaffold（client-state / offline-sync / runtime-perf / navigation / app-lifecycle / error-ux / requirements-scoping / scaling-evolution / architecture-diagram）与偏薄 orchestrator 已按合同填实；另新建 `cn-mobile-hybrid-webview`，networking 补 **BFF + 客户端接口交互层（API facade）**，scoping 补交付形态矩阵；冷启动拆 **TTID/TTFD** + 缓存 **tier 边界**；分栈杠杆见 `runtime-perf` providers（android/ios/rn/flutter/kmp）；详见 `validate.md`。
