# Validate — 交互/业务呈现状态机（mobile）

> 协议：`meta/skill-distill/SKILL.md`。allow-new-block = **no**。  
> 与 frontend 同构 claim；本文件只记 **端侧差异** 与本 pack 落地路径。  
> WebBridge：事后确认 daemon/extension 正常；FE validate 已更正误判说明。

## 与 FE 共用（ACCEPT）

三层分离、客户端≠域权威、enum→transition table 阶梯、超时→reconciling、hide≠authz。

## Mobile-only Validate

| Claim（决策句） | 裁决 | Strength | Route / Landing |
|-----------------|------|----------|-----------------|
| Kill mid-submit → resume 靠 remote domainStatus + reconciling，不本地半写域状态 | ACCEPT | 默认 | `client-state` + `error-ux` + `app-lifecycle` |
| Deep link 进 wizard 步必须被同一 transition 规则 gate | ACCEPT | 默认 | `client-state` stress |
| Outbox pending ≠ domain `paid` | ACCEPT（已有强化） | 默认 | `error-ux` / `offline-sync` |
| KMP 可共享状态模型；平台 banner/CTA 留 provider | ACCEPT | 可选 | `client-state` deep-dive |
| 承诺 OEM 后台永活以完成支付态迁移 | REJECT | — | `app-lifecycle` 已禁 |

## Landed

- `cn-mobile-client-state` SKILL + deep-dive（独立份，mirror FE + kill/deep-link）
- `cn-mobile-remote-state` clarify/stress/don't
- `cn-mobile-error-ux` stress
- `cn-mobile-design` guardrail + heading
