# design-doc-review overlay — cn-ai-dev

评分由 `meta/design-doc-review/SKILL.md` 加载。此处只放 **AI 工程变更工作流** 特化闸；家族 Clarify/Stress/Pivot 等见 core。

## Quantify dimensions

对齐 `REASONING-LOOP` ai-dev 行 + `cn-ai-dev-autonomy-contract`：人闸数量与名称、重试上限、证据等级、blast-radius 等级、不可逆动作清单。

## Compose gates

| 检查项 | Pass 标准 | 典型失败 | When required |
|--------|-----------|----------|---------------|
| Heading provenance | 标题含 owning `cn-ai-dev-*` | 无 skill 标签 | 该 pack 定稿/回复 |
| 变更类型 | 主类型唯一；混意图有序；OOS 具名 | 未分类就开写；hotfix 顺便大重构 | 始终 |
| 瘦上下文 | Constitution/Map/Status/History 清晰；Surface≠route（modal/route-state/**permission/deep-link/job/webhook/migration**） | 文件树游记；主链弹框/权限/后台任务被当次要省略；只登 HTTP 漏第二写入路径 | 棕地/高自治 |
| 代码优先写回 | 触达 Flow 才更新 Map；无锚点不增句；**单一契约真源**优先于散文 | 每 PR 全仓重绘；手抄 OpenAPI；wiki/mock/实现三套并行当真理 | 有行为/契约变更 |
| 自治合同 | 预算表 + 不可逆确认 + 重试上限；built≠done；**读点 R0–R5 + 写点 A/B/C** | 默认可上 prod；作者自评 PASS；未 R0 就实现 | 高自治 / continue |
| 决策文档 | 难逆决策有替代方案 + 验证路径 + reversal | 只有「选了 X」；聊天当 ADR | 架构/边界/迁移 |
| 证据 | PASS/FAIL/UNVERIFIABLE；FE/Mobile 可视或设备证据；BE 契约+第二路径/迁移共存 | 计划冒充 executed；两边各绿但契约不是同一份；迁移无对账 | 称 built/merge-ready |
| Review 分级 | L0–Ln；钱/鉴权/**migration**/deep-link 不得私降 | 一律 L0；AI 分数豁免 blocker | 称 merge-ready |
| 不越界 | 无产品 JTBD 深写、无分布式百科、无 CI 平台 YAML 冒充本域 | 用微服务选型当工程流程 | 始终 |

## Hot decision axes（delta 优先扫）

1. 变更主类型  
2. 人闸密度 / 不可逆清单  
3. 证据等级（local vs review vs release）  
4. 是否先 research / brownfield-align  
5. 是否唤起 product / 某 `cn-*-design` / delivery  
6. 重构是否行为锁定  
7. 续跑 stop-after 点  
8. 残壳 settled：A 恢复 / B greenfield  

## Inconsistency heuristics

- 类型=hotfix 却包含大规模 rename/抽象  
- 自治合同写「无人闸」但含 prod 发布  
- Map 声称主链路却无文件/测试锚点  
- 称 merge-ready 但 verification=UNVERIFIABLE  
- 把 `cn-design-doc-review` 与 code review 混为一谈  
- 产品 MVP/拒做在本 pack 重写且不链 `cn-product-*`  
- AI 分数豁免 critical blocker  

## Skills composed prefix

`cn-ai-dev-*`（编排器记为 `cn-ai-dev-design`）
