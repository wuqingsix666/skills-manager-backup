# Kong 官方来源

核对日期：2026-10-11。仅保存链接与原创笔记，没有下载完整仓库。文档可能包含商业插件、Konnect 或不同版本内容；以实际发行和 schema 为准。

| 来源 | 用途 |
| --- | --- |
| [Kong/kong](https://github.com/Kong/kong) | 官方仓库、源码与许可证入口 |
| [Routes](https://developer.konghq.com/gateway/entities/route/) | 路由匹配与路径处理 |
| [Key Auth](https://developer.konghq.com/plugins/key-auth/) | Consumer 凭据与认证行为 |
| [Rate Limiting](https://developer.konghq.com/plugins/rate-limiting/) | local / cluster / redis 策略与拓扑限制 |
| [Rate Limiting 配置参考](https://developer.konghq.com/plugins/rate-limiting/reference/) | 按所选版本核对参数 |
| [Key Auth handler](https://github.com/Kong/kong/blob/master/kong/plugins/key-auth/handler.lua) | 认证实现入口 |
| [Key Auth schema](https://github.com/Kong/kong/blob/master/kong/plugins/key-auth/schema.lua) | 配置字段核验入口 |
| [Rate Limiting handler](https://github.com/Kong/kong/blob/master/kong/plugins/rate-limiting/handler.lua) | 计数与拒绝逻辑入口 |
| [Rate Limiting schema](https://github.com/Kong/kong/blob/master/kong/plugins/rate-limiting/schema.lua) | 参数、策略与兼容性入口 |

本文库不代表 Kong 官方发布或背书。实验配置尚未在实际 Kong 实例运行，没有生产兼容性、压力或精确计费验收结论。
