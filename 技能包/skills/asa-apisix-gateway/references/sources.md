# APISIX 官方来源

核对日期：2026-10-11。仅保存链接与原创笔记，没有下载完整仓库。在线文档及 master 链接会更新，使用时先选择实际 release tag。

| 来源 | 用途 |
| --- | --- |
| [apache/apisix](https://github.com/apache/apisix) | 官方仓库、release 与许可证入口 |
| [Configure Routes](https://apisix.apache.org/docs/apisix/getting-started/configure-routes/) | Route 与 Upstream 的基本关系 |
| [key-auth](https://apisix.apache.org/docs/apisix/plugins/key-auth/) | Consumer 凭据、鉴权配置与隐藏凭据 |
| [jwt-auth](https://apisix.apache.org/docs/apisix/plugins/jwt-auth/) | JWT 鉴权与参数说明 |
| [limit-count](https://apisix.apache.org/docs/apisix/plugins/limit-count/) | 计数 Key、策略与拒绝响应 |
| [limit-req](https://apisix.apache.org/docs/apisix/plugins/limit-req/) | 速率与突发流量限流 |
| [key-auth.lua](https://github.com/apache/apisix/blob/master/apisix/plugins/key-auth.lua) | 鉴权实现阅读入口 |
| [jwt-auth.lua](https://github.com/apache/apisix/blob/master/apisix/plugins/jwt-auth.lua) | JWT 实现阅读入口 |
| [limit-count.lua](https://github.com/apache/apisix/blob/master/apisix/plugins/limit-count.lua) | 计数限流实现阅读入口 |

本文库不代表 Apache APISIX 官方发布或背书。包含的配置为学习草案，没有进行真实部署、负载测试或生产兼容性验收。
