# COMPAT — 上游钉扎与服从关系

> **tier:** unmanaged · 本目录附属  
> **目的:** 二次开发与 `packs/cn-ai-dev` 升级时，谁说了算、允许偏多少。

## 服从顺序（高 → 低）

1. **家族硬规矩** — `AGENTS.md` · `meta/OWNERSHIP.md` · docs-protocol 路径闸  
2. **cn-ai-dev 内核合同** — 各 `SKILL.md` · `philosophy.md` · pack `OWNERSHIP.pack.md` · pack review overlay  
3. **本目录约束** — DESIGN-INVARIANTS · FORBIDDEN · ARTIFACT · INVOCATION  
4. **lx 实现细节** — 路径名、脚本语言、宿主绑定、模板文案  
5. **unmanaged 笔记** — periphery / 本目录的草案叙述（可改；冲突时上调级文件）

## 依赖假设

| 项 | 要求 |
|----|------|
| 安装 | 消费方已安装 **完整** `cn-ai-dev` 积木（非残缺子集冒充全包） |
| 引用 | 只引用裸 skill 名；不 pin 到本仓相对路径拷贝 |
| 版本 | lx 发布说明应记录「验证过的 cn-ai-dev 版本或 commit 范围」（实现时填） |
| 缺口 | 上游缺外围能力 → 加在 lx；**不**在 fork 的 skill 正文里「补理念」 |

## 允许的本地扩展

- `.lx/` 目录名、额外日志文件（不得取代 verification/review 必填）  
- checker 实现语言与更严规则（可更严，不可更松到违反 FORBIDDEN）  
- 宿主命令别名（语义须映射到 invocation 环）  
- 瘦壳种子内容（须仍服从写点 A/B/C）  
- P2 配置三分与 custom 幸存  

## 不允许的漂移

| 漂移 | 处理 |
|------|------|
| 改「可逆默认自治 / 禁默认 auto-ship / 三事实」 | 拒绝；提 issue 回 pack distill，不在 lx 改语义 |
| 本地 skill 与上游同名不同义 | 拒绝；改名并标明非 cn-ai-dev |
| 上游 skill 行为变更 | lx 跟随上游；更新 COMPAT 验证范围与试点回归 |
| 笔记与 pack 冲突 | 以 pack 为准；改笔记 |

## 升级检查清单（lx 维护者）

- [ ] 重跑一条 iterate → ready-for-PR（试点）  
- [ ] checker 仍否决：缺 verification、缺独立 review、默认 ship  
- [ ] 无复制 skill 长文的新漂移  
- [ ] custom overlay 未关闭硬闸  
- [ ] 记录本次验证的上游版本  

## 与 periphery 笔记关系

[scaffold-draft](../lx-ai-dev-periphery/scaffold-draft.md) / [gap-vs-peers](../lx-ai-dev-periphery/gap-vs-peers.md) 提供动机与草案；**兼容性与否决以本目录 P0 文件为准**。
