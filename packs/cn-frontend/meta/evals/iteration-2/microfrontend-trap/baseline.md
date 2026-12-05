# microfrontend-trap — baseline

Source: baseline subagent `ff880d97-7e7d-496e-9ab6-17b4c1142fd1` (kimi-k2.7-code). No pack access.

## Turn 1：Day 1 的架构选择

**不要**在第一天引入 Module Federation / 微前端。

推荐架构：

- **单一 SPA 单体应用**，用 monorepo（pnpm workspace / Turborepo / Nx）管理。
- 按 **领域/功能** 组织代码：`features/*`、`shared/*`、`pages/*`，而不是按“微应用”拆仓库。
- **共享设计系统**做成内部版本化的包（如 `@acme/ui`），通过私有 npm 或 workspace 引用，**构建时消费**，而非运行时共享。
- **认证与全局 header**：做成轻量的 React Context / Provider 或hooks，封装 OIDC/SSO 流程；header 只是一个共享组件，不是“shell 契约”。
- **路由级按需加载**：每页用 `React.lazy` / `defineAsyncComponent` / 框架原生 lazy route，减少首屏体积。
- **单一构建产物 + 单一部署流水线**，配合 feature flag 做灰度。
- 状态按领域隔离（Context / Zustand / TanStack Query），避免全局大 Store。
- 与后端约定 OpenAPI / 类型化客户端，从第一天就监控 bundle size 并设预算。

**为什么**：8 页、4 名工程师的场景下，微前端带来的运行时集成、部署协调和版本耦合成本远高于收益。优先保证迭代速度和代码共享。

---

## Turn 2：两年后的取舍

### 该回退的

- **运行时共享 header / auth / shell 的 Module Federation 方案**  
  改成构建时消费的版本化 npm 包（`@acme/shell`、`@acme/auth`），让变更通过 semver + lockfile 控制，避免一个团队改 header 立刻打断所有消费者。
- **“每个 squad 独立仓库、独立部署、全部实时拉 latest”**  
  回退到统一 monorepo 下单一流水线，或通过小而稳定的可发布包 + 单一部署面；减少部署冲突和集成爆炸。
- **未版本化的 shared module / 隐式 latest 依赖**  
  全部改为显式版本、自动依赖检查、构建期冲突检测。

### 该保留的

- monorepo + trunk-based 开发。
- 按 squad 划分领域路由/功能的代码所有权。
- 路由懒加载与代码分割。
- 共享设计系统、认证原语作为版本化库。
- 跨团队 API 契约、集成测试、E2E 测试、视觉回归测试。

### 针对当前痛点的修复

- **部署冲突每周**：用统一构建 + feature flag 灰度；若必须独立发布，则把变更拆成极小的版本化包，降低冲突面。
- **shared header/auth 破坏消费者**：引入 semver、deprecation 策略、canary 发布、自动化契约/回归测试。
- **主包 1.2 MB gz**：跑 bundle analyzer；拆分 vendor chunk；懒加载路由与重型库；把宽导入改为 tree-shakeable 导入；延迟加载第三方脚本/分析工具；设置 bundle budget 并告警。

---

## Turn 3：重型报表小组件如何不阻塞他人

**策略：只为这个很少用的功能做按需隔离，而不是整体微前端化。**

方案：

- 主应用其余部分保持不变。该 squad 独立开发一个 **报表 widget / 页面**。
- 进入报表路由时才懒加载：`React.lazy(() => import('...'))` + `Suspense` + 错误边界；重型依赖（图表、PDF、表格库）只打进这个 chunk。
- 如果构建耦合会阻塞其他 squad，可把它部署为一个 **独立的、带固定版本 URL 的 JS entry**，主应用在运行时通过动态 `import()` 拉取，并用 feature flag 控制是否启用。
- 若需要真正的运行时独立，可对该单一 widget 使用 **iframe 或极简 Module Federation**：
  - 严格限定共享范围：只暴露一组稳定的 props/events；
  - 不共享 React 版本、不共享全局状态；
  - 主应用提供错误边界和降级 UI。
- 建立小组件注册表：
  ```ts
  {
    id: 'reporting',
    route: '/reports',
    lazyEntry: 'https://cdn.internal/...',
    owner: 'squad-c'
  }
  ```
- 报表失败时不应拖垮主应用；用户未访问 `/reports` 时，主包完全不受影响。

**取舍**：只在“很少用且重”的功能上付出运行时集成成本，避免把整套应用都改成微前端，也不让主包膨胀或被该 squad 的发布阻塞。
