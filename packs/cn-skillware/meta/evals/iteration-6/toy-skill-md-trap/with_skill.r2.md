# with_skill r2 — toy-skill-md-trap（独立复答 · R2）

## Turn 1 · `cn-skillware-design` 编排

**Clarify** · `cn-sw-requirements-scoping`：主类 **pipeline**（EngOps）。拒 skill-creator 作架构母版。OOS：玩具单 SKILL、默认 agents/。MVP：阶段入口+DAG+checker+双宿主+薄 SKILL。Failure→veto：假完成=script。

预算：表面4；门禁≥80%初值；配置3层；Tier1–2 CI；入口≈500。

**Surface** · `cn-sw-runtime-surface`：skills/scripts/commands；agents/ 否。

**Determinism** · `cn-sw-determinism-boundary`：complete≠聊天 done；阶梯 exists→shape；exit 0/1/2。

**Routing** · `cn-sw-routing-catalog`：description=路由 API；Tier2 近失 vs creator / cn-agent；禁双 always-on 路由器。

**Progressive** · `cn-sw-progressive-load`：index-only 入口；阶段 refs；禁根文件塞满阶段正文。

**Config** · `cn-sw-config-overlay`：三分≠`.pipe` 产物。WHAT：**A+C**；**B/D defer**。WHEN：v1 **无缝**（写明）。Stop hook≠lifecycle seam。形态：域内 custom toml/templates。

**Verify/Pack**：Tier1+行预算；update→setup。

Stress/Pivot：假完成、creator 撞路由、根膨胀；Pivot→catalog。

## Turn 2

拒 creator brief→单 SKILL 主路径；拒全阶段进根。先坏：矮化+膨胀。决策：When NOT + index/phase-refs 不变。
