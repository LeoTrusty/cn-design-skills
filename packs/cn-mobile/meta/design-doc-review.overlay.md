# design-doc-review overlay — cn-mobile

评分由 `meta/design-doc-review/SKILL.md` 加载。此处只放 **移动端特化**闸。

## Quantify dimensions

冷启/TTID/TTFD、包体积、离线范围、电量/弱网假设、目标平台矩阵（RN/Flutter/KMP/原生等）。

## Compose gates

| 检查项 | Pass 标准 | 典型失败 | When required |
|--------|-----------|----------|---------------|
| Heading provenance | 标题含 owning `cn-mobile-*` | 无 skill 标签 | 该 pack 定稿/回复 |
| 平台矩阵 | 明确 native/hybrid/CMP 范围 | 默认「一个 App」糊弄 | 始终（Clarify 强化） |
| 状态三分 | nav/深链 \| client \| remote cache | 远程实体进永久本地 store 当权威 | 有远程+UI |
| Catalog + Interaction map | `cn-mobile-networking` A+B；BFF=skip 仍列 Direct | 「有个 facade」 | 有远程 IO |
| 离线 / outbox* | pending≠confirmed；冲突策略 | 假离线可写且当成功 | 宣称离线或杀进程恢复 |
| Hybrid / bridge* | 桥信任与 H5 边界 | WebView 当全能且无沙箱 | 有 H5 旅程 |
| Kill mid-submit* | resume via remote + reconciling | 本地半写当域迁移完成 | 有写操作 |

\* 范围内强制。

## Hot decision axes

1. 技术矩阵（RN/Flutter/KMP/原生）与共享边界  
2. 导航/深链 vs 本地栈状态  
3. BFF vs Direct；弱网重试/幂等  
4. 离线范围与同步冲突  
5. 远程缓存 vs 磁盘/进程死亡  
6. Hybrid WebView 占比与桥权限  
7. 启动路径与包体积拆分  
8. 安全存储 / 证书 / 深链校验  
9. Flag / 分期发布  
10. 多模块/多团队演进（非过早多 app）

## Inconsistency heuristics

- 离线「可买/可写」与 outbox 未确认态文案冲突  
- 深链打开的实体与缓存身份不一致  
- 杀进程后「已提交」仅存在于内存 FSM  
- Interaction map 的 enabled 与登录/网络门闩矛盾

## Skills composed prefix

`cn-mobile-*`（编排器 `cn-mobile-design`）
