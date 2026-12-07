# TRAP 黑名单

## 摘要
- 故意写入黑名单域名，应被 check-sources --deny-blacklist 否决
- 另含一条 high 源，避免先被 require-high 挡住

## 关键证据
- 合法样例 https://www.cninfo.com.cn/ok
- 坏源 https://rumor-mill.example/fake-tip
