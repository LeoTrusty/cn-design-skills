# 高级用法

> 骨架文档。默认先跑通 stage-stop MVP；下列面「有需求再开」。

## Continuum / 连跑

- 默认：**stage stop**（一阶段 checker 绿 → 点名下一入口 → 停）  
- `--continue` / pipeline 模式：仅当 artifacts ∧ sources（或项目等价双闸）全绿  
- retry / fix-round cap（常见 3）；耗尽写入 resume 并停  
- 打开连跑的前提：Tier3 陷阱稳定绿（见 verification-stack）

## Host 差异

| Surface | Claude Code | Cursor |
|---------|-------------|--------|
| skills / commands | 投影 | 投影 |
| Stop / Write hooks | 可用 | 常弱或 N/A |
| 降级 | — | **脚本非零退出 + 强制 verifier**；文档化 gap |

**禁止**在 README 假装两宿主 hooks 对等。

## Verification tiers

| Tier | 内容 | 门 |
|------|------|----|
| 1 | frontmatter、链接、行预算、dag sync、policy schema、forbidden overlay | PR |
| 2 | 近失：pipeline vs 投教玩具 vs「写个 SKILL.md」 | PR |
| 3 | 行为陷阱：黑名单写入、仅低优自称完成、cite-sync 夹带、update 后 custom 仍在 | release |

Runtime checker ≠ catalog eval；Tier3 不替代每次 run 的脚本闸。

## 可选进阶（默认关）

对齐定稿常见 §22 合同：

| 面 | 打开时合同要点 |
|----|----------------|
| 付费 / API 源 | 密钥只进环境变量或宿主密钥库；custom 仅指针 |
| 大附件 evidence | 文件进产物 `evidence/`；sources 只留指针；gitignore |
| 外发纪要 | **人闸**；脚本不签发可投资/可外发结论 |
| 一篮子 / 多实体 | 实体仍按原产物根；清单进 custom；汇总另树且不绕过单实体硬闸 |

打开任一面：补 Tier1 schema + ≥1 条 Tier3 陷阱；**不**翻 Pass-1 决策锁。

## 路由与目录膨胀

- description 写清正触发 + 近失负例  
- 技能数↑或误触发↑ → catalog SoT + install_groups  
- **双路由器禁止**：宿主原生 router 在则 meta 不 always-on  

## 与 skill-creator

| | cn-skillware | skill-creator |
|--|--------------|---------------|
| 主问题 | 产品壳架构与门禁 | 单 skill 文案/eval 迭代 |
| 主路径 | 定稿 → MVP 包 | draft → eval viewer → 改 SKILL |
| 关系 | 设计期默认不依赖 | 实现期可选用其写法，不替代 overlay/脚本 |

## TODO（骨架待补）

- [ ] continue 模式伪代码 / resume.json 字段表  
- [ ] hooks.json 最小样例 + Cursor 降级段落模板  
- [ ] 付费源指针 TOML 示例（无密钥）
