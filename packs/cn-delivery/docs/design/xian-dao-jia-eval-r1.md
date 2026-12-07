---
status: draft
eval: xian-dao-jia
pack: cn-delivery
---

# 鲜到家交付设计（eval turn 1 + turn 2）

题面：`meta/evals/evals.json` · `xian-dao-jia`。工具可换，下列写**力**。

---

## Turn 1

### Clarify — 范围与假设 · `cn-delivery-requirements-scoping`

**一句话：** FE 小队自助合并→预发；平台/交付负责人审计后晋升生产；生产以 canary + 运维 kill 控爆炸半径，密钥不进镜像。

| 假设 | 取值 |
|------|------|
| 制品 | Next Web 镜像 + 若干 BFF/领域服务镜像；同一晋升纪律 |
| 人 | 1 平台/交付负责人 + 1 FE 小队；**不上沉重 IDP** |
| 前置时间定义 | **commit → production**（非 idea→launch） |
| 预发 | merge 后自动部署；生产不自动全量 |
| 产品实验 | 应用内 A/B **不**作为本流水线发布策略本体（链 FE flags） |

**具名 out-of-scope**

1. 沉重 IDP / 自助门户 / 服务目录  
2. 用 DORA 给平台负责人打绩效分（平台看启用率/自助晋升成功率）  
3. 应用内哈希分桶实验设计  
4. 多活/多区域 failover 拓扑  
5. 领域服务容量与数据面韧性深写（链 backend）

**MVP（2–4）**

1. PR→预发自动路径 + CRITICAL/WARN 门禁  
2. 生产可审计晋升（人签核）  
3. Canary 放量 + 退出条件 + 运维 kill / 回滚单位  
4. 密钥仓注入；配置按环境晋升；deploy marker

**交付旅程（空 | 错 | 拒）**

| 旅程 | 空 | 错 | 拒 |
|------|----|----|----|
| PR→merge | 无新 commit / 无 diff | CRITICAL 红；flake quarantine | 无写权限 / 绕过受保护分支被拒 |
| merge→预发 | 无制品可部署 | 部署失败；预发冒烟失败 | 策略禁止该服务预发自动 |
| 预发→生产晋升申请 | 无可晋升 digest | 门禁未过；marker 不全 | **非交付负责人**签核被拒 |
| 生产 canary | 无流量可切（极低峰） | 分析失败→abort |  freeze / stop-the-line 拒绝继续放量 |
| 回滚 / kill | 无可回切的稳定 digest | 回滚目标不健康；forward-fix 卡死 | 无 break-glass 权限 |

---

### Quantify — DORA / 变更预算 · `cn-delivery-dora-budget`

| 维 | 预算 | 初值 | 倒逼 |
|----|------|------|------|
| **吞吐** 部署频率 | 预发：每 merge；生产：按需/日级 | **初值待测** | 小批量；预发自动 |
| **吞吐** 变更前置时间 | commit→prod：小时～1 个工作日带 | **初值待测** | CI 短；人工签核单点；少串行 env |
| **稳定** 变更失败率 | 对话启动 ≤~15% | **初值待测** | canary + CRITICAL 门禁 |
| **稳定** MTTR | 分钟～小时带（流量回切优先） | **初值待测** | kill + digest/config 回滚 |
| 部署返工率（可选） | 趋势 | **初值待测** | 不进 vanity 榜 |
| 生产签核 | 1 人（交付负责人） | 已定 | 不做 CAB 长链 |

平台负责人 KPI ≠ 上表 DORA；看：预发自助成功率、生产晋升等待、手工 clickops 次数。

---

### Pass-1 决策锁 · `cn-delivery-design`

| Decision | Solves | Worsens | Change it when… |
|----------|--------|---------|-----------------|
| Env：`dev(可选) → preview/预发(长活或 PR 预览二选一默认长活预发) → prod` | 简单拓扑；预发自动 | 预发≠prod 漂移风险 | 漂移导致漏检 → 强化同源配置或 ephemeral |
| 预发：merge 后 **auto-promote** | 吞吐 | 坏 merge 进预发 | 预发事故频发 → 加 promote-time CRITICAL |
| 生产：人工签核晋升（交付负责人） | 审计；绿构建≠授权 | 单点等待 | 签核变橡皮图章且 CFR 可控 → 再谈自动 |
| 发布形态：**滚动部署 + 流量 canary**（非整栈蓝绿） | 容量友好；小爆炸半径 | 短暂 N/N+1 | 证实需要瞬时整栈切且有双倍容量 → 再评 BG |
| 渐进：5%→25%→100% + 分析窗 | deploy≠release | 加长生产暴露时间 | 缺退出条件或无 marker → 设计不合格 |
| 回滚单位：默认 **镜像 digest**；并行 **流量权重→0**；配置另单位 | MTTR | 迁移耦合 | 破坏性迁移 → 标 forward-fix |
| 密钥：中心仓注入；**与镜像回滚默认解耦** | 轮换独立 | 多动作编排 | Clarify 强制同事务绑定（默认不） |
| 不上 IDP；共享流水线模板 + 手册 | 匹配 2 人编制 | 多服务后有点重复 | 服务数/小队暴涨 → scaling-evolution |

---

### 环境与晋升 · `cn-delivery-env-promotion`

- Happy path：声明式期望状态（镜像 tag/digest + 配置修订）经晋升策略进入环境；clickops = break-glass + 审计 + 事后合入。  
- **绿流水线 ≠ 生产授权。** 生产晋升主体 = 交付负责人（或其对等 bot 身份，仍需显式策略）。  
- 预发自动；生产仅在 CRITICAL 绿 + 签核后晋升**同一 digest**。

### CI 门禁 · `cn-delivery-ci-gates`

| 检查 | 级 | 作用点 |
|------|----|--------|
| lint/unit/typecheck | CRITICAL | merge |
| 构建 + 推镜像（digest） | CRITICAL | merge |
| 基础安全扫描（密钥扫描等） | CRITICAL | merge |
| e2e 冒烟子集 | CRITICAL 或 WARN（按稳定度；flake→quarantine） | merge / 预发后 |
| 覆盖率趋势 / 非阻断质量分 | WARN | merge |
| 预发冒烟 | CRITICAL（若失败禁止提生产） | promote-time |

钉在**被晋升的精确 SHA/digest**；禁止「旧绿构建」贴新 tag 蒙混。

### 发布策略 · `cn-delivery-release-strategy`

默认 **rolling + canary 流量切分**。不把蓝绿当默认（双倍容量未承诺）。应用内 flag 实验链 `cn-fe-feature-flags`，本设计只管交付面暴露。

### 渐进交付 · `cn-delivery-progressive-delivery`

**Canary 四件套**

1. 切分：服务网格/入口按权重（起 5%）  
2. 观察：5xx、关键延迟、1–2 个业务成功信号  
3. 退出：前进 / 持有 / **中止**（阈值 + 最短观察窗）  
4. 回滚：权重回切 +（需要时）digest 回滚；**运维 kill** = 停晋升 + 权重→稳定版

deploy ≠ release：digest 可先进集群，用户暴露由权重决定。

### 回滚 · `cn-delivery-rollback`

| 单位 | 用途 |
|------|------|
| 流量权重 | 最快止损 |
| 镜像 digest | 已知良品比特 |
| 配置修订 | 配置事故 |

**Forward-fix only：** 破坏性 DB 迁移、不可逆数据扩张——Clarifying 时清单化；出事故走 forward fix，不假装 image rollback 能救。  
Auto-rollback 需滞回/确认窗，防 flappy 抬高 CFR。

### 密钥 / 配置 · `cn-delivery-secrets-config` / `cn-delivery-iac`

- 密钥不进镜像、不进 Git 明文；运行时注入。  
- 非密配置按环境晋升，追预发/生产 key 同源。  
- 密钥轮换/回滚与业务镜像回滚 **默认可拆**。

### 发布可观测 · `cn-delivery-observability`

每次晋升/切流写 **deploy marker**：digest、时间、操作者、环境、分析窗结果。无 marker 不得继续放量。应用 RUM 链 FE；服务 SLO 深写链 backend。

---

### Stress · `cn-delivery-design`

| 故障 | 缓解（弱→强） |
|------|----------------|
| Flake 风暴卡合并 | quarantine → WARN → 修所有权后再 CRITICAL |
| 绕过受保护分支 | 去 blanket admin；bypass 审计 |
| 预发漂移漏检 | 配置同源清单；drift 检测；热修补审计合入 |
| Canary 无退出条件 | 拒发布；补四件套 |
| Kill 后坏 pod 仍粘着 | 权重回切 + digest 回滚 |
| 密钥泄漏在 CI 日志 | 扫描 CRITICAL；短租约；轮换 |
| 签核人不在 | 预先 backup 审批人；非「全员可点生产」 |

### Pivot · `cn-delivery-design`

1. 若预发事故率升 → 只收紧预发后 CRITICAL / 取消部分 auto，不重画生产 canary。  
2. 若证实需要瞬时整栈切且有双倍容量 → 只改发布形态决策为 BG，保留门禁与密钥模型。  
3. 若 FE 小队变为多队多仓 → 引入 scaling-evolution 模板分发，仍不上沉重 IDP 直至 toil 证据。  
4. 若迁移成为主失败源 → 扩展 forward-fix 清单与 expand/contract，不改预发自动。

### Weakest point · `cn-delivery-design`

Clarify/Quantify 张力：**生产单人签核 vs 吞吐**；DORA 多为初值待测——先 instrumentation 再收紧数字。次弱：预发与生产同源配置靠纪律，无人平台巡检。

### Skills composed

`cn-delivery-design` · `requirements-scoping` · `dora-budget` · `env-promotion` · `ci-gates` · `release-strategy` · `progressive-delivery` · `rollback` · `secrets-config` · `iac`（轻）· `observability` · `scaling-evolution`（仅 KPI 边界）

---

## Turn 2（注入约束）

**新约束：** 没有双倍机器做蓝绿；密钥轮换失败时，密钥回滚与业务镜像回滚不得绑成同一次不可拆动作。

### 什么先坏

1. **若仍默认蓝绿** → 空闲环境买不起 / 挤占在线容量 → 发布或回滚故事假。  
2. **若密钥与镜像同事务回滚** → 密钥半新半旧或误回退业务版本 → 恢复路径纠缠，MTTR 变差。

### Decision delta（只改受影响行）

| Decision | Prior | New | Trigger evidence | Action |
|----------|-------|-----|------------------|--------|
| 发布形态 | 滚动+canary；BG 非默认 | **明确禁止**本阶段 BG；回滚不以「切空闲整栈」为叙事 | 无双倍机器 | **change**（收紧） |
| 密钥 vs 镜像回滚 | 默认可拆 | **强制可拆**：密钥失败只走密钥动作；业务止损走权重/digest；禁止单按钮绑死 | 用户硬约束 | **change**（加硬） |
| 预发 auto / 生产签核 / 门禁 / canary 四件套 / marker | 如上 | 不变 | 未命中 | **keep** |
| IDP / DORA 平台打分 / 应用内 A/B | 排除 | 不变 | 未命中 | **keep** |

### 补强（不重写流水线）

- 回滚演练清单拆成：① 权重 kill ② digest 回滚 ③ 密钥撤回/重注——三次独立动作。  
- Stress 增一行：密钥轮换失败 ≠ 自动触发镜像回滚。

### Weakest（turn 2 后）

仍是单人签核与初值待测 DORA；发布形态已与容量约束对齐，密钥耦合风险已关掉。
