# iteration-1 SUMMARY · cn-tool-framing

**Verdict：pass**（n=1 落地冒烟）  
套件：3 异域工具案例 · 全部 with > base · 落地断言 with 臂 6/6。
## 分数

| Exercise | Domain | with | base | Δ | 断言 with |
|----------|--------|-----:|-----:|--:|----------|
| git-commit-cli | 本地 git CLI | 34 | 7 | 27 | 6/6 |
| tickets-mcp | 内部工单 MCP | 35 | 8 | 27 | 6/6 |
| browser-cli-companion | CLI+companion | 35 | 7 | 28 | 6/6 |

mean Δ ≈ **27.3**（远高于 hint 8）。

## 差距归因

| 臂 | 表现 |
|----|------|
| with-skill | 三问定主类；OOS 三元组；工具指标；turn2 只改受影响行；references 溯源 |
| baseline | AI→MCP / 虚荣指标 / 四包双写 / skill-only / 付费漏斗→frontend；无 composition |

## Judge 校准

strong≈34 · weak≈7–11 · 分带不重叠（见 `judge-controls.json`）。

## 限制

- n=1；非方差结论。  
- with-skill 为同会话维护者作答（真实读 references），非独立盲评。

## Next

- 可选 n≥3 方差  
- trigger 近失可另开轻量检查  
- 授权后再 git commit  
