# design-doc-review overlay — cn-agent

评分由 `meta/design-doc-review/SKILL.md` 加载。此处只放 **Agent 系统特化**闸。

## Quantify dimensions

工具/步延迟、并发会话、token 与 $、成功率/评估门、上下文窗与压缩预算。

## Compose gates

| 检查项 | Pass 标准 | 典型失败 | When required |
|--------|-----------|----------|---------------|
| 工具信任边界 | MCP/插件 ≠ 权威；host allowlist + sandbox + HITL | 「接了 MCP 就安全」 | 有工具 |
| Prompt 通道 | 检索/工具输出当 **data** 非 system policy | KB 进 system 提示当政策 | 有工具或 KB |
| 编排 vs 生命周期 | stop/cancel/resume/双流在 run-lifecycle | 只写 loop 不写宿主 | 有托管/流式 |
| Typed judgment* | 灰区闸位置写清；非默认再套一层散文 LLM | 用「再问一次模型」当唯一闸 | 有 gate/route/verify/stop 灰区 |
| 权限 / HITL | allow/ask/deny 在 host；藏 UI ≠ 授权 | 只靠 prompt 禁写 | 有副作用工具 |
| Evals / 观测* | 轨迹 + 质量门或显式 defer | 无证据可改进 | 宣称可上线闭环 |

\* 范围内强制。Agent 旅程用 **用例/run**，不要求「屏幕空错拒」字面；core 的失败路径 = 工具失败/拒绝/失控停止。

## Hot decision axes

1. 单 loop vs 多 agent（过早分裂）  
2. 工具协议与收据（receipts）  
3. 权限：allowlist / sandbox / HITL 落点  
4. 记忆：remember vs retrieve；压缩策略  
5. RAG/KB：ACL 与通道隔离  
6. Run 宿主：流式、checkpoint、取消  
7. Typed judgment / 置信带 vs 散文再调用  
8. 成本路由与模型选择  
9. 观测与 eval 门  
10. 10×：目录/模型迁移

## Inconsistency heuristics

- 「工具只读」但 schema 含写副作用  
- 停止条件与 runaway 预算未挂钩  
- KB 引用当政策；Weakest 谈注入却无通道隔离  
- 多 agent 图与「单小队 cheapest」无 trigger 并存

## Skills composed prefix

`cn-agent-*`（编排器 `cn-agent-design`）
