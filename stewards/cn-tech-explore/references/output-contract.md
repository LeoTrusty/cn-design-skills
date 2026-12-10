# 输出合同

根：resolve `output_root`（默认 `.steward/explore/out`）。  
每次 run：`out/<slug>/` 三文件。同 slug 重跑覆盖，并在 brief 注明 rerun。

## 三文件

| 文件 | 用途 |
|------|------|
| `channel-report.md` | 通道诚实声明；network 未 skip 时必有 `fetch_method:`（见 `channels.md`） |
| `candidate-map.md` | 候选表；**行数 ≤ max_candidates** |
| `landscape-brief.md` | 人读总览；summary-first |

可选（不进 checker）：`network-notes.md` 长摘录。

### candidate-map 建议列

`| 候选 | 来源通道 | 切点/为何相关 | 信心 | 未验证 |`

计数：表格数据行（非表头、非空行）；超 `max_candidates` → checker 红。

### landscape-brief 节形

1. 第一个 `##` 必须是 `摘要` 或 `Summary`（3–5 子弹）  
2. 正文须出现标题含：`发散轴`、`候选`、`通道`（可用 `##` / `###`）  
3. 禁残留 `{{…}}`；禁散文 `TBD`/`待确认`（fence 内忽略）  
4. **不**写 Adopt 终裁；**不**写 Next gate 到其他 skill  

## 完成闸

```bash
python3 stewards/cn-tech-explore/scripts/check_explore_out.py --repo . --slug <slug>
```

exit 0 才可标 explore complete；exit 1 结构失败；exit 2 usage。
