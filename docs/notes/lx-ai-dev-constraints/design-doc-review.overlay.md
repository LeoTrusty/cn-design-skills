# design-doc-review overlay — lx 二次开发产品定稿

> **tier:** unmanaged · 本目录附属  
> **用法:** 审「lx 外围产品 / 插座」设计文时，在家族 `cn-design-doc-review` 之上叠加本闸。  
> **上游:** [`packs/cn-ai-dev/meta/design-doc-review.overlay.md`](../../../packs/cn-ai-dev/meta/design-doc-review.overlay.md)（执行环定稿仍用 pack overlay）。

## 何时用本 overlay

| 审什么 | overlay |
|--------|---------|
| 一次变更的 ai-dev 执行合同 / 编排回复 | **pack** `cn-ai-dev` overlay |
| lx 脚手架、命令矩阵、artifact 根、机检、安装方式 | **本文件** |
| 两者都有 | 两闸都过；冲突服从 [COMPAT.md](./COMPAT.md) |

## Compose gates（lx）

| 检查项 | Pass 标准 | 典型失败 |
|--------|-----------|----------|
| 插座定位 | 明确「消费 cn-ai-dev，不复制内核」 | 再蒸一套 skill 百科 |
| 裸名驱动 | 执行路径只列裸 `cn-ai-dev-*`；无本地长文真源 | 内嵌改写版 SKILL |
| 落盘合同 | 有 change-id 根 + 阶段文件表 + checker | 「聊完即完成」 |
| 默认档位 | ready-for-PR；禁默认 auto-ship | 默认 `/ship --deploy` |
| Forbidden | 硬闸不可被 overlay 关掉 | custom 关 verification |
| 归属切刀 | lx 拥有 vs 消费 vs 链出表齐全 | 假 product / 假 CI |
| 上游钉扎 | 声明依赖已安装 pack；服从关系清楚 | 静默 fork 合同 |
| 读写点 | 承认 R0–R5 / A/B/C；未 R0 禁实现 | 跳过 context |
| 证据 | Plan ≠ evidence；三事实不合并 | 口嗨绿 |
| 试点诚实 | P0/P1 先于平台 UI | 先做大控制台 |

## Hot decision axes（lx 设计文优先扫）

1. artifact 根命名与最小文件集  
2. 宿主命令集合（是否误带 ship）  
3. checker 硬/软边界  
4. 与 skillware 壳的边界（P2 是否过早）  
5. 链出字段是否薄（是否复制域 SKILL）  
6. 升级路径：custom 是否幸存  
7. 如何验证「仍 invoke 上游 skill」  

## Inconsistency heuristics

- 文称「只做外围」却新增 `cn-ai-dev-*` 同名本地 skill 正文  
- 自治写「无人闸」同时含 prod 发布  
- checker 可配置为 skip 却称生产级  
- 缺口表要求 P0 瘦壳，设计却从 P2 安装器开工  
- 把 notes 本目录写成「已升格 protocol」

## Skills / 合同 composed 前缀

设计文应标明消费：`cn-ai-dev-design` + 相关 `cn-ai-dev-*`；lx 自有块标 `lx-artifact` / `lx-checker` / `lx-host`（名称可改，须可区分于 pack）。
