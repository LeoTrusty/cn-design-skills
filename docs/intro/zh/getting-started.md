# 快速开始

[English](../en/getting-started.md) · [中文索引](./README.md)

## 1. 安装一个 pack

```bash
npx skills add https://github.com/LeoTrusty/cn-design-skills --path packs/cn-frontend

git clone git@github.com:LeoTrusty/cn-design-skills.git
cd cn-design-skills
npx skills add ./packs/cn-frontend
claude --plugin-dir ./packs/cn-frontend
```

把 path 换成：`cn-product` · `cn-backend` · `cn-mobile` · `cn-agent` · `cn-delivery` · `cn-skillware` · `cn-ai-dev`。

**组合安装**：业务链通常至少装 product + frontend + backend；Skill 产品装 skillware。见 [组合用法](./composition.md)。

## 2. 复制提示词（鲜到家）

### 产品

```text
请按 cn-product-design 做产品定范围（不要写前后端/CI）：
生鲜电商小站「鲜到家」，普通消费者，Web 优先。
要：特价+分类、列表筛选、PDP、购物车结算、订单；登录后猜你喜欢。
请输出：一句话问题、假设、成功指标、旅程优先级、MVP(2–4)+拒做、handoff 给哪个设计 pack。
```

### 前端

```text
请按 cn-frontend-design 做 C 端前端设计（Next App Router 可默认）：
鲜到家：首页特价+分类 → 列表筛选排序 → PDP → 购物车结算 → 我的订单。
约束：列表/PDP 可 SEO 收录；登录后猜你喜欢；1 个 FE 小队，不上微前端。
```

### 后端

```text
请按 cn-backend-design 做「鲜到家」交易链路：浏览/加购/下单/支付回调/履约；
防超卖；写清库存、幂等、状态机；每个选型含 solves/worsens/change-it-when。
```

仓库内完整提示词与定稿 → [鲜到家旅程](./journeys/xiandaojia.md)

## 3. 期望看到什么

好的回复应有：**假设与拒做、数字预算表、决策表、故障表、Pivot、Weakest、Skills composed**。  
若只有「建议用某某框架」散文 → 不合格，让 Agent 按 `cn-*-design` Answer contract 补齐。

下一步：[核心概念](./concepts.md) · [子模块](./modules/README.md) · [资深路径](./senior-path.md)
