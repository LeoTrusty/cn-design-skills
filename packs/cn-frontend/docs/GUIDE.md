# Frontend design GUIDE

失败信号（对齐家族推理环）：

1. 未澄清就铺组件树  
2. 无预算数字谈「性能优化」  
3. 只点名 Redux/Zustand 不说 solves/worsens  
4. 把服务端真相塞进客户端全局 store  
5. 忽略加载失败 / 空态 / 权限拒绝  
6. 约束一变（SSR、多端）整树推倒  
7. 接口/路由含糊，无法写出关键 URL 与状态归属  
8. 把 Vue/其他栈百科塞进 React 默认配方  
9. 未测量就铺满 `useMemo` / 虚拟列表  
10. 为三页 MVP 上微前端  
11. 把 React Query 结果同步进 Zustand「方便全局读」  
12. 用运行时微前端去「优化 LCP」  
13. 答完没有 Decision 表 / 未点名最弱点  
14. 有远程 IO 却无 Edge API catalog / Interaction map（只写「用 Query / BFF」散文）  

成功：澄清 → 预算 → 组合积木 → 权衡 → 压测 → 可转向。
