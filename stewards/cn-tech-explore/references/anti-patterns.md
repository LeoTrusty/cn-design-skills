# 反模式

| 反模式 | 为何坏 | 正确 |
|--------|--------|------|
| 单文/单库深读冒充 explore 完成 | 不是发散地图 | 多源候选图；深证另开 research |
| 缺三文件 / checker 红仍称 done | 假完成 | 先 `check_explore_out` |
| 假装扫过 awesome / 本地库 | 证据谎言 | `EMPTY_SOURCE` / `UNREACHABLE` |
| 整棵 awesome 当已读 | 上下文爆炸、假覆盖 | 轴匹配子图再深读 |
| 候选超过 max_candidates | 无限 sweep | 截断并说明取舍 |
| 把 `out/` 登 Map beachhead | 污染触达 | 产物留 `.steward/explore/out` |
| 清单与 out 糊同一目录无区分 | 配置被当产物 | 清单在 explore 根；产物在 `out/` |
| 本轨写主码 / Adopt 终裁 | 越界 | stop；人另开会话 |
| 配置写进 docs.toml | 抢 docs 面 | 只用 `explore.toml` |
| 缺 toml / 空 local 当 Scaffold gap 先拦 | 错切 docs 合同 | resolve ensure **创建** toml；local 空=`EMPTY_SOURCE` |
| 缺 toml 不 ensure 仍称 overlay 已落盘 | 假配置 | 跑 resolve（默认 ensure）或 `init_explore_config` |
| ensure 覆盖已有 toml/清单 | 抹团队 overlay | 只建缺失；永不 overwrite |
| 主题归档时把 `local_repos_md` 改成单指主题文件、掏空入口 | 默认入口失效、多主题无法叠加 | 入口保持 `local-repos.md`；主题 md 用 include 或 toml 数组 |
| 串 docs-protocol / research handoff | 合同无下游 | 本面停在 LandscapeBrief |
| webbridge/直连失败仍标 network OK | 假完成 | `UNREACHABLE` + `fetch_method: none` |
| 缺 `fetch_method:` 称 network 完成 | checker 红 / 不可审计 | 按 channels 合同写明 |
| `network_fetch_talk` 配置了但 SKILL 不读 | dead key | resolve 吐出 + 通道步必读 |
| overlay/缝指示「失败也写 OK」 | Forbidden | 拒收；改话术 |
