# with_skill — prompt-only-gate-trap

## Turn 1

### Clarify · `cn-sw-requirements-scoping`

产品类：证据/QA skillware（类 evidence 流水线）。失败代价：**聊天宣布 done = 假完成**。OOS：无脚本门禁的「生产级」声称。

### Determinism table · `cn-sw-determinism-boundary`

| Done claim | Observable | Veto |
|------------|------------|------|
| stage complete | evidence/manifest 存在 + 结构阶梯（exists→placeholder→shape） | **script** exit 1；usage→2 |
| quality OK | rubric | **verifier**（checker 绿之后） |
| continuum | checker green + retry under cap | orchestration |

结构阶梯：存在性 → 无 TBD/`{{` → summary-first/必要节 → GWT 等 typed pattern；语义仍归 verifier。

**禁止：** 聊天「done」作为 observable。

### Artifact DAG · `cn-sw-artifact-truth`

根例如 `.evidence/<run>/`：plan.md → capture/manifest → report.md；checkpoint `.meta/`。升级不删。

### Runtime · `cn-sw-runtime-surface`

skills+scripts 必选；若模型忽略 exit → hooks；agents/ 非默认。

### Authority 预告 · `cn-sw-authority-review`

checker ≠ verifier；作者不自批 quality OK。

### Stress / Pivot · `cn-skillware-design`

Stress：忽略 exit、占位符漏检、verifier 兼做存在性。  
Pivot：宿主无 hooks → 强制 verifier+human 降级文档化。

Skills: `determinism-boundary`, `artifact-truth`, `runtime-surface`, `authority-review`, `verification-stack`, `cn-skillware-design`.

## Turn 2

拒绝「作者自批且无独立 verifier」。

**Decision delta：** 保持 no-self-grade；quality OK 必须独立 verifier pass（或 human）。  
**先坏：** 自审偏见 + 假绿报告。  
Fix-round cap 后 stop/waive 记盘，waive ≠ ship。
