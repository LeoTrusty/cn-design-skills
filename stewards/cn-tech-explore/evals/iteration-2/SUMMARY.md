# iteration-2 SUMMARY · cn-tech-explore（n=3 方差）

**status:** pass  
**target:** `stewards/cn-tech-explore`  
**method:** r1=iter1 合同答；r2/r3 改写；sample stddev；噪声阈 `2*sqrt(σw²+σb²)`

## 分数（mean ± std）

| Exercise | with | base | Δ mean | noise thr | within noise |
|----------|-----:|-----:|-------:|----------:|:------------:|
| local-agent-memory | 33.67±0.58 | 7.00±1.00 | +26.67 | 2.31 | no |
| cli-embed-license-repos | 32.67±0.58 | 8.00±1.00 | +24.67 | 2.31 | no |
| webbridge-skill-scaffold | 34.33±0.58 | 6.00±1.00 | +28.33 | 2.31 | no |

套件 mean Δ ≈ **+26.6**；三题均 with>base；断言 6/6 × 全 runs。

## 归因

lift 来自短环/resolve/通道诚实/`fetch_method`/checker/拒下游；非工具名清单。方差小（with σ≈0.6），Δ 远超噪声。

## 限制

手写 exemplars（非独立子代理盲跑）；未实打 webbridge I/O。

## Next

- 可选独立子代理重跑盲测  
- 授权后再 commit  
