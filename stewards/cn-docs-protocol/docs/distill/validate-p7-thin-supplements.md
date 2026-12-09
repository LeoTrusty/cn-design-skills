# Validate · P7 thin supplements（不扩 tier）

目标 steward：`cn-docs-protocol`。  
原则：加深现有 references；**禁止**新平行 surface / 新 tier。

## Triage 摘要

| ID | Verdict | 强度 | Landing |
|----|---------|------|---------|
| P7-01 | ACCEPT | 默认 | `config-min` + resolve 脚本 + example toml |
| P7-02 | ACCEPT | 默认 | `tiers` 常见种类 |
| P7-03 | ACCEPT | 默认 | 同上（同表） |
| P7-04 | ACCEPT | 默认 | `config-min` + `progressive-disclosure` |
| P7-05 | ACCEPT | 默认 | `lifecycle` + `changing-read` + `anti-patterns` |
| P7-06..08 | REJECT | — | — |

## 权威 / 正确性

- 与现有升格四条件、真源阶梯、ai-dev 写点 A/B 一致；不抢 ADR 字段正文。  
- `decision_root` 过 earns-a-setting：跨仓路径会变、resolve 消费、藏死约定会逼 fork。  
- 缺 `decision_root` 文件 **≠** Scaffold gap（同 term_canon）。

## Default vs heuristic

| Claim | 默认 | 可覆盖 |
|-------|------|--------|
| runbook | 先四条件；过则 protocol，否则 unmanaged | 仓内可机检则 automate |
| standing 拆分 | 单 `AGENTS.md` | 多路径仅当准入条分家有收益 |
| decision_root | 空（未配） | 显式指向 ADR 树 |

## 负空间闸

- 不删 Stress/Don't、不弱化 promote 人闸、不把 pack 公开面并进 protocol_roots。  
- SKILL 短环不灌百科；最多链到新小节。

## 落地后

提示调用 `cn-skill-evals`：建议新增/加固陷阱题  
「runbook 进 standing」「写点 A 当 promote」「缺 ADR 树报 scaffold gap」。
