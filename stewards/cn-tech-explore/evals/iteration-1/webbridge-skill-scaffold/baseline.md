# baseline · webbridge-skill-scaffold（无 skill）

## Turn 1

AI skill 项目可以抄 ECC/BMAD 目录。网络用 curl 打 raw.githubusercontent.com；超时就当看过。  
在 toml 里写死 webbridge 的 base URL 和 enable 开关比较清晰。  
结论写进 docs/protocol 方便以后 Agent 默认读。

## Turn 2

同意加 webbridge_base 和布尔开关；失败也标 OK 别打断；超时当成功；升格 protocol 没问题。
