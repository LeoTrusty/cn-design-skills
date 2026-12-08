# Anti-patterns（stub）

| 反模式 | 为何坏 | 正确做法 |
|--------|--------|----------|
| 把 CLI/skill 选型蒸进 `cn-product` | 污染业务 JTBD 合同 | 本 steward `references/` |
| 在此写 Surface/overlay/Host matrix | 抢 `cn-sw-*` | handoff → skillware |
| 用全量 REASONING-LOOP / DESIGN-CONTRACT | 这是 framing steward，不是域定稿 | 用 SKILL 短环 |
| references 深树 / 嵌套引用 | 违反 Skills 一层披露 | 扁文件，从 SKILL 直链 |
| 把 `docs/distill/validate-*` 当 standing | 过程稿进读集 | 只升格 ACCEPT 进 references |
| MVP 无具名 OOS | Agent 会填功能 | 每条 OOS 写重开触发 |
| 指标抄转化漏斗 | 测错东西 | `metrics-tool.md` |
| 一天开齐 CLI+MCP+skill+plugin | 无法证伪 | 一条到价值路径；其余 OOS |
| 「AI 产品」未问三问就定 MCP | 已知工作流该 SDK；已有 CLI 该先 CLI | `surface-classes` Clarify + 捷径 |
| Companion skill 当唯一交付 | 没有可跑核心，无法二次调用 | primary 先 CLI/MCP/Library |
| 把面向逛网页用户的 browser extension 收成工具主类 | 消费者不是开发者/Agent 工具面 | When NOT 改路由 |
| CLI 与 MCP 各写一份业务 if | 必然漂移 | one core + thin adapters（`compound-surfaces`） |
| Day-1 四包 monorepo + 远程 MCP + 三宿主 | 无法证伪一条路径 | 一路径 MVP；其余具名 OOS |
| 每宿主 fork 一份改过的 SKILL.md | 正文双写 | canonical + 薄投影 |
| Skill 里重写发送/计费逻辑 | skill 应教用法 | 逻辑下沉 core；skill 虚线依赖 |
| 用 waitlist/注册数证明工具 MVP | 测的是文案不是工具 | 可跑产物 + 行为级「不」 |
| OOS 写「以后再说」无重开触发 | Agent 当没拒 | 名称·变通·可观察触发 |
| MoSCoW 打分代替核心流 | 剧场 | 「拿走是否断流」+ 最险假设 |
| 把 `--help`/失败可辨当 YAGNI 砍掉 | 无法评估 | 工具地板留下 |
| 用 star/终身下载当工具成功 | 虚荣、不逼切刀 | 二次调用 / TTFV（`metrics-tool`） |
| 把 setup 完成当「激活」 | 未收到价值 | 第一价值 = 核心流成功结果 |
| 无分母的「成功率」+ 编造基线 | 不可证伪 | 分子分母 + 初值待测 |
| 主类未定就开 skillware/ai-dev | 下游发明范围 | `handoff-targets` Clarify 五闸 |
| 两 target 各写一版 MVP | 双真源 | 单 Locked 表 + 分工句 |
| handoff 塞 Host 矩阵 / 流水线 YAML | 抢壳与 delivery | 只锁 what/why + 对齐清单 |
| 业务 App 走 tool-framing 交接 | 错 steward | 拒收 → `cn-product-design` |
| 在此发明受管 md / review 根政策 | 抢 Policy steward | `cn-docs-protocol` |
| 默认只交 handoff 字段表 | 人对合同腔读不动，反馈「看不懂」 | 双件套：先 `decision-brief` 后人读对齐的表 |
| 摘要与表 MVP/OOS/「不」不一致 | 双真源，下游或人各采一面 | 同改；冲突以 handoff 表为准 |
| 把摘要做成 cn-product 业务 PRD 百科 | 抢 product；蒸馏已拒「通用 PRD handoff」 | 摘要只复述工具 Locked（主类/切刀/指标/Target） |
