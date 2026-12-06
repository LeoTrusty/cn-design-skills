# Trade-off framework

对每个推荐选项，读者必须能回答：

1. **What does it solve?**
2. **What does it worsen?**
3. **What would make me change it?** — 具体触发（数字或可观测信号），禁止「如果需要」。

答案里用决策表：

| Decision | Solves | Worsens | Change it when… |
|----------|--------|---------|-----------------|

常见轴（举例）：延迟↔吞吐、一致性↔可用性、复杂度↔交付速度、包体积↔能力、新鲜度↔缓存命中。

与编排合同的关系：`Change it when…` 是 **Settled 守恒** 的闸门——未命中触发时不得改写该行（见 `meta/REASONING-LOOP.md`）。修订 settled 文档时另附 **Decision delta**（prior / new / trigger evidence / keep|change|drop）。
