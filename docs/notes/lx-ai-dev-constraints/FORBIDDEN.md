# FORBIDDEN — 禁改清单 / Forbidden overlay

> **tier:** unmanaged · 本目录附属  
> **对齐:** skillware「Forbidden overlay」理念；硬闸 **不可**被团队 custom 关掉。  
> **用途:** 二次开发配置、模板、宿主命令、PR 自检的否决表。

## 绝对禁止（设计与实现）

| # | 禁止项 | 为何 |
|---|--------|------|
| 1 | 默认 auto-ship / 无人值守上生产 | philosophy + delivery 边界 |
| 2 | 复制 `cn-ai-dev` skill 长文进 lx 并当执行真源 | 双真源；升级必漂 |
| 3 | 在 lx 或 `cn-ai-dev/skills` 长出假 product / FE / BE / CI 百科 | OWNERSHIP |
| 4 | 用人聊天 LGTM / 模型口述代替命令证据 | Plan ≠ evidence |
| 5 | 作者自评即 PASS，跳过机检与独立审 | author ≠ grader |
| 6 | 静默降 CONSTRAINTS（ignore、skip 测、空 stub 当绿） | 质量债务倍增 |
| 7 | 把 `WAITING` / 停着聊天当成门禁已过 | 状态词表 |
| 8 | 止血 / hotfix 夹带重构或新功能 | change-router |
| 9 | 调研轨改主分支业务码（无提升闸） | research 合同 |
| 10 | 未 R0 进入实现环 | autonomy / context |
| 11 | 打回上游节点引擎 / 人闸三动作菜单当 skill 合同 | R6 REJECT |
| 12 | 用 overlay/config **关闭**下列硬闸 | 见下节 |

## Forbidden overlay（配置不得关闭）

二次开发若提供 `custom/` 或环境开关，**不得**允许关闭：

- artifact 存在性 / 非空机检  
- `require` 独立 review（宣称 ready-for-PR 时）  
- blacklist：禁止默认 ship、禁止跳过 verification  
- `UNVERIFIABLE` 不得记为 PASS  
- retry cap 静默抬高  
- 把 checker 改成「软通过 / warn-only 即绿」（除非具名临时 waive 且留审计）

允许 custom 的：路径别名、模板文案、试点仓名单、非硬闸的提示词语气——且 **升级须幸存**（P2 对齐 skillware 三分）。

## 刻意不做（产品范围）

- PM→Architect→UI→…→Deploy 九角色默认全管道  
- 未试点先做大而全「AI 研发平台」UI  
- 绑死单一外部 review bot（如 Greptile）为唯一闸  
- 把 `docs/distill/sources-*` 当日常开发纪律  
- 把本 notes 目录升格为 protocol 而不走人闸  

## 发现违规时

1. Checker / review **FAIL**，不得继续宣称 built / ready-for-PR。  
2. 具名 waive 仅覆盖「人接受残留风险」；**不得**改写证据行。  
3. 结构性偏离（双真源 skill、假域百科）→ 回滚设计，不 waivable。
