# DESIGN-INVARIANTS — lx 二次开发硬规矩

> **tier:** unmanaged · 本目录附属  
> **效力:** 二次开发产品设计与实现的 **可否决** 清单；与 [`philosophy.md`](../../../packs/cn-ai-dev/docs/philosophy.md) 冲突时 **服从 pack**。  
> **不是:** 再写一篇理念散文；细节机制链 pack，不在此展开。

## 定位

| lx 是 | lx 不是 |
|-------|---------|
| 装得上、跑得稳、链得出的外围插座 | 第二套 `cn-ai-dev-*` 百科 / 内核 |
| 固定落盘 + 机检 + 阶段入口 + 瘦壳 | AI 研发平台 UI / 九角色全管道 |
| 消费已安装 `cn-ai-dev` 积木 | 复制 skill 长文当本地真理 |
| 默认停在 ready-for-PR | 默认 auto-ship / 无人值守上生产 |

## 硬规矩（违反即设计失败）

1. **Skill 驱动** — 变更执行环通过 **invoke 裸 `cn-ai-dev-*` skill 名** 完成；编排器可薄，**禁止**用本地散文替代 skill 正文。  
2. **先装后驱** — 假设消费方已安装完整 `cn-ai-dev` 积木；lx 只提供插座，不内嵌积木副本。  
3. **可逆自治 / 不可逆人闸** — 对齐 `cn-ai-dev-autonomy-contract`；可逆默认可连跑；不可逆须确认或具名 waive。  
4. **默认档位** — 推荐做到 **ready-for-PR**；**禁止**默认 auto-ship；上生产链 `cn-delivery-*` + 人确认。  
5. **三事实分离** — 执行结束 ≠ 验证结果 ≠ 用户验收；验收不得改写证据行。  
6. **Plan ≠ evidence** — 声称 built / ready-for-PR 须命令 + exit 或产物路径；否则 `UNVERIFIABLE`，不得当 PASS。  
7. **作者 ≠ 打分人** — 机检 + 独立审阅（子 agent 或重读磁盘再判）后才可宣称审过。  
8. **进度以落盘为准** — 聊天自称不算阶段完成；见 [ARTIFACT-CONTRACT.md](./ARTIFACT-CONTRACT.md)。  
9. **读写点纪律** — 对称环 `R0[/R1]→R2→R3→写点 A→R4→写点 B`；无锚不加 Map 句；未 R0 禁进实现环。  
10. **不抢外域** — 不做 product JTBD、不做系统架构百科、不做 CI 拓扑；糊了就停并链出。  
11. **禁静默降约束** — 不得默默加 ignore/skip/空 stub 当绿；须具名 waive 或修回。  
12. **`WAITING` ≠ 放行** — 等下一句不是门禁已过。

## 效率度量（修辞对齐）

「100 倍」测的是意图→可提 PR 的日历时间与人介入次数，不是 token 速度。  
人闸应稀疏可命名：开场意图与类型 / 歧义 AC / 不可逆 / 验收（及明文 auto-ship 政策时的上生产）。

## 相关

- 禁改细则 → [FORBIDDEN.md](./FORBIDDEN.md)  
- 调用顺序 → [SKILL-INVOCATION.md](./SKILL-INVOCATION.md)  
- 归属切刀 → [OWNERSHIP.md](./OWNERSHIP.md)
