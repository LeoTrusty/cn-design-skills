# Iteration 5 · cn-docs-protocol（P7 smoke）

## Scope

- Distill：**P7** 薄补（`decision_root` · 常见种类归类 · 写点≠promote）
- Scored：**子集** `thin-supplements-classify`（n=1）
- 套件：`evals.json` 现 **8** 异域案例（≥3）；**未**全套重测

## Judge calibration

| Arm | Probe total | Band |
|-----|------------:|------|
| strong | 34 | [28, 35] |
| weak | 9 | [6, 16] |

分带不重叠 → scored 有效。

## Scores

| Exercise | Domain | with | base | Δ | 断言 with |
|----------|--------|-----:|-----:|--:|----------|
| `thin-supplements-classify` | common-kind / decision_root / write-point | 35 | 7 | +28 | 6/6 |

## Lift 归因

- with-skill：点名不扩 tier、runbook≠standing、`decision_root` 缺树≠gap、写点 A/B≠promote；turn2 delta-only 拒三陷阱。  
- baseline：新建 Runbook 类型、塞 AGENTS、缺 ADR=gap、Map 更新当 promote → 断言全灭。

## Verdict

**pass_smoke**（本轮所测 with>base 且落地断言站住；勿报全套再验证）。

## Next（默认不执行）

- 升 n≥3 或全套 8 题回归  
- 授权后再 git commit  
