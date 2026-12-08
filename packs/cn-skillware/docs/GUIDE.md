# cn-skillware GUIDE

生产级 **Skill 产品（Skillware）** 设计指南：像设计 Web/App 一样设计可安装、可配置、可验证的 skill/agent 产品壳。

## 是什么 / 不是什么

| 是 | 不是 |
|----|------|
| 运行时表面、脚本门禁、产物 DAG、配置三分、打包宿主 | Anthropic `skill-creator` 玩具脚手架 |
| 定稿级架构（可审、可升级） | 本仓 distill / 维护协议本身 |
| pipeline / 平台级 skillware 产品设计 | `cn-agent`（应用内工具/记忆）或 `cn-ai-dev`（改业务代码） |

## 何时用

- 要做「可安装 + 团队可配置 + 脚本能否决假完成」的 skill 产品
- 多阶段产物落盘、升级不能抹 custom / 产物
- 需要 Cursor + Claude 等多宿主投影，且诚实标 hooks 缺口

入口：`cn-skillware-design` · `/design-skillware` · agent `cn-skillware-orchestrator`

## 先看这两张图 / 两页

1. **[architecture.md](./architecture.md)** — 输入→编排→定稿→MVP；文档分层  
2. **[scenarios.md](./scenarios.md)** — 复制轻开口（本 pack 自定义调用说明书）

## 文档地图

| 文档 | 读什么 |
|------|--------|
| [architecture.md](./architecture.md) | 用法架构、目录职责、防迷路 |
| [scenarios.md](./scenarios.md) | **轻开口场景**（别人最该找） |
| [philosophy.md](./philosophy.md) | 为何可配置、脚本优先、和玩具级差在哪 |
| [guide/features.md](./guide/features.md) | 积木能力地图（`cn-sw-*`） |
| [guide/config-overlay.md](./guide/config-overlay.md) | 可配置：三分目录、custom 幸存、Forbidden |
| [guide/from-design-to-mvp.md](./guide/from-design-to-mvp.md) | 定稿 → MVP 落地（示例：ashare-research） |
| [guide/advanced.md](./guide/advanced.md) | continuum、宿主差、Tier、可选进阶 |
| [design/](./design/) | **定稿 SoT**；重开口 [simple_prompt.md](./design/simple_prompt.md) |
| [distill/](./distill/) | 蒸馏校验（维护者） |

仓级索引（链接桩）：[docs/intro/zh/modules/skillware](../../../docs/intro/zh/modules/skillware/) · [packs.md](../../../docs/intro/zh/packs.md) · pack [README](../README.md)

## 最小路径（骨架）

1. 复制 [scenarios.md](./scenarios.md) 一条需求级开口（**不必**先写 MVP/OOS 表）  
2. `/design-skillware` → 定稿落到 `docs/design/`（MVP/OOS/六块合同由定稿产出）  
3. 按 [from-design-to-mvp](./guide/from-design-to-mvp.md) scaffold 出厂包 + custom / 产物三分  
4. Tier1 结构 + fixtures 冒烟；再开高级面（见 [advanced](./guide/advanced.md)）

## 失败信号（速查）

1. 只交一篇投教长文 `SKILL.md`，无脚本门禁 / 无产物根  
2. 把 custom 与产物糊在同一棵会被 update 覆盖的树里  
3. 用 overlay 关掉 blacklist / require-high 硬闸  
4. 聊天宣布 done，checker 红仍自称完成  
5. Cursor 无 hooks 却声称与 Claude Stop 对等  
6. 答完没有 Decision 表 / 最弱点 / 组成的 `cn-sw-*`  
7. 让用户把定稿合同当开口作业（应指向 scenarios 轻输入）

成功：澄清 → 量化 → 组合积木 → 权衡 → 压测 → 可转向。
