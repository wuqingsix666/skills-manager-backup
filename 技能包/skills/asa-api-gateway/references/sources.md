# 官方资料索引

核对日期：2026-10-11。链接为原项目或官方文档；内容会随版本变化。本文仅做索引与原创摘要，不附第三方源码或整篇手册。

| 方向 | 官方仓库 | 优先文档 |
| --- | --- | --- |
| APISIX | https://github.com/apache/apisix | https://apisix.apache.org/zh/docs/apisix/getting-started/configure-routes/ |
| Kong | https://github.com/Kong/kong | https://developer.konghq.com/gateway/entities/route/ |
| Traefik | https://github.com/traefik/traefik | https://doc.traefik.io/traefik/reference/routing-configuration/http/middlewares/forwardauth/ |
| Envoy | https://github.com/envoyproxy/envoy | https://www.envoyproxy.io/docs/envoy/latest/intro/arch_overview/security/ext_authz_filter |

## 主题入口

- APISIX API Key：https://apisix.apache.org/zh/docs/apisix/plugins/key-auth/
- APISIX JWT：https://apisix.apache.org/zh/docs/apisix/plugins/jwt-auth/
- APISIX 配额窗口：https://apisix.apache.org/zh/docs/apisix/plugins/limit-count/
- APISIX 速率节流：https://apisix.apache.org/zh/docs/apisix/plugins/limit-req/
- Kong Key Auth：https://developer.konghq.com/plugins/key-auth/
- Kong Rate Limiting：https://developer.konghq.com/plugins/rate-limiting/
- Kong 插件作用域：https://developer.konghq.com/gateway/entities/plugin/
- Traefik RateLimit：https://doc.traefik.io/traefik/reference/routing-configuration/http/middlewares/ratelimit/
- Envoy 本地限流：https://www.envoyproxy.io/docs/envoy/latest/configuration/http/http_filters/local_rate_limit_filter
- Envoy 全局限流：https://www.envoyproxy.io/docs/envoy/latest/intro/arch_overview/other_features/global_rate_limiting

## 更新方法

先记录将要使用的具体发行版本，再打开对应版本的官方页面核对字段、默认值、插件可用性和部署限制。把变更范围与来源一并记录，不以 `latest` 文档代替任意历史安装版本的契约。
