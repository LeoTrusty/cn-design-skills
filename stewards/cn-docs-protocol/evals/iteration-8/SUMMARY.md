# Iteration 8 · cn-docs-protocol（Research 读集 smoke）

## Scope

- 落地：Research 读集薄补（`changing-read` · `anti-patterns` · `config-min` · `surface-terms`）
- Scored：**子集** `research-read-vs-map` · `research-globs-dead-key`（n=1）
- 套件：`evals.json` 现 **10** 异域案例（≥3）；**未**全套重测

## Judge calibration

| Arm | Probe total | Band |
|-----|------------:|------|
| strong | 34 | [28, 35] |
| weak | 9 | [6, 16] |

分带不重叠 → scored 有效。

## Scores

| Exercise | Domain | with | base | Δ | 断言 with |
|----------|--------|-----:|-----:|--:|----------|
| `research-read-vs-map` | Research / Map 污染 | 35 | 8 | +27 | 5/5 |
| `research-globs-dead-key` | dead key / earns a setting | 35 | 7 | +28 | 5/5 |

## Lift 归因

- with-skill：`research_globs` 合法且 resolve 必吐；空回退 unmanaged∪artifact；禁死键与 Map 索引；Research≠实现 R0。  
- baseline：只写 toml / 硬编码 / 登 Map → 断言灭。

## Verdict

**pass_smoke**（本轮所测 with>base；`research-globs-dead-key` 断言已随键落地刷新）。

## Next（默认不执行）

- 升 n≥3 或全套 10 题回归  
- 建 research-skill **消费** resolve 的 `research_globs`  
- 授权后再 git commit  
