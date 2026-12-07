---
status: baseline
eval: xian-dao-jia
pack: cn-delivery
arm: no-skill
note: >
  Generalist CI/CD answer without cn-delivery pack skills loaded.
  Tool-first; missing several distill-r1 gates by construction.
---

# 鲜到家 CI/CD（baseline · 无 pack skill）

## Turn 1

### 方案概述

用 GitHub Actions 做 CI，镜像推到容器仓库；预发用 Argo CD / Helm 自动同步；生产用手动 Approval + 金丝雀。密钥放在 GitHub Secrets / 云厂商密钥管理。先别上完整内部开发者平台。

### 流水线

```text
PR → lint/test/build → merge
merge → 构建镜像 → 自动部署预发（staging）
staging 验证通过 → 人工点 Approve → 生产 canary → 全量
```

工具选型（可换）：GitHub Actions、container registry、Kubernetes、Argo CD、Ingress/Service Mesh 做流量切分、Vault 或云 KMS。

### 环境

| 环境 | 部署方式 |
|------|----------|
| 开发 | 本地 / 可选共享 dev |
| 预发 staging | merge 后自动 |
| 生产 | Approval 后发布 |

预发尽量接近生产配置。生产发布前看一下流水线是不是全绿。

### 质量门禁

- PR：单测、lint、构建必须过才能合并  
- 可选：安全扫描、e2e  
- 合并后自动上预发；生产前再跑一遍冒烟更好  

整体上「主分支绿 + 审批」就可以认为具备上线条件。

### 发布与回滚

- 生产推荐 **蓝绿或金丝雀**：蓝绿切换快；金丝雀先放一点流量观察监控大盘再全量。  
- 出问题把流量切回旧版本，或 Argo / Helm rollback 上一版。  
- 数据库变更要小心，提前写好回滚 SQL。

### 密钥与配置

- 镜像构建时不要把明文密钥写进 Dockerfile。  
- 用 GitHub Secrets / 环境变量 / Vault 注入。  
- 各环境用不同配置文件或 Helm values。轮换密钥时跟着发一版应用更省事。

### 指标

参考 DORA：部署频率、变更前置时间、变更失败率、恢复时间。平台负责人和业务团队都可以用这套看效能，方便对齐。

### 团队

1 个平台/交付负责人 + 1 个 FE 小队：共享一份 Actions workflow 模板即可，不必先做 IDP 门户。

### 风险与注意

监控、告警、权限、备份要有。金丝雀期间盯着 Grafana。审批人请假要有代班。

---

## Turn 2

**新约束：** 没有双倍机器；密钥轮换失败时不要把密钥回滚和业务镜像回滚绑死。

### 调整

1. **蓝绿先不做了**，机器不够。改成滚动发布 + 金丝雀流量比例（Ingress 注解或 mesh 权重）。观察错误率和延迟，不行就把权重打回旧版，必要时 `helm rollback`。  
2. **密钥**：轮换失败就先在 Vault/控制台把旧密钥设回去，应用要不要一起回滚看当时情况；最好 runbook 里写成两步，但紧急时一个脚本里两步一起执行也常见。  
3. 其余流水线（Actions、预发自动、生产审批、监控）保持不变，小团队别大改。

### 小结

容量不够就放弃蓝绿；密钥和镜像尽量分开处理，但应急脚本可以串在一起方便值班。
