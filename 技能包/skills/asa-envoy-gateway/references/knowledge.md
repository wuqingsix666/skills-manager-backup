# Envoy 知识库

核对日期：2026-10-11。核对时官方 `latest` 页面标示 1.40.0-dev；它是滚动开发文档，不代表稳定发行版。正式应用前固定实际发行版本、镜像摘要与对应 API 文档。[来源索引](sources.md)

## 请求链路

Listener 接收连接，选择网络过滤器链；HTTP Connection Manager（HCM）将字节转成 HTTP 请求事件，并管理日志、路由与 HTTP 过滤器。HTTP 请求进入过滤器链，Route 选择目标 Cluster，最终由 router 过滤器转发。Cluster 描述上游集群，Endpoint 是实际地址。[HCM](https://www.envoyproxy.io/docs/envoy/latest/intro/arch_overview/http/http_connection_management.html)

不要把 HCM 和 HTTP router 过滤器混成一个组件，也不要把 Envoy Gateway 的 Kubernetes 策略直接粘贴进 Envoy Proxy 的 bootstrap 配置。Envoy Gateway 是独立控制平面项目，可管理 Envoy Proxy；本技能以 Proxy 概念和 v3 配置为主。

## JWT 与外部鉴权各管什么

`jwt_authn` 根据 provider 与规则验证 JWT，涵盖签名、签发者、受众和时间约束；校验签名需配置 JWKS，来源可以是本地或远端。注意受众字段未配置时不检查受众。JWT 有效只说明凭据满足规则，不意味着可访问任意业务对象。[JWT 官方说明](https://www.envoyproxy.io/docs/envoy/latest/configuration/http/http_filters/jwt_authn_filter.html)

`ext_authz` 将允许或拒绝请求的决定委托给外部 HTTP/gRPC 服务，可实现账号状态、角色或策略查询。超时、服务错误与明确拒绝应分别观测；`failure_mode_allow` 决定外部服务异常时是否放行，学习示例取 false，实际取值要明确业务后果。[ext_authz](https://www.envoyproxy.io/docs/envoy/latest/configuration/http/http_filters/ext_authz_filter.html)

需要先验证 JWT，再按已验证声明做外部授权时，将相应过滤器按这个顺序配置在 router 前，并显式设计可信 metadata 或头的传递。客户端直接提交的“用户 ID”头不能自动成为可信身份。避免只解码声明、不验签就授予权限。

## 两层限流

HTTP `local_ratelimit` 使用令牌桶，默认范围是单个 Envoy 进程，也可配置到下游连接；多个进程的独立桶不会自然变成集群总额度。还需检查过滤器是否启用且 enforced，否则可能只有观察数据，没有实际拒绝。[本地限流](https://www.envoyproxy.io/docs/envoy/latest/configuration/http/http_filters/local_rate_limit_filter.html)

常见全局方案是 HTTP `ratelimit` 过滤器将路由动作产生的 descriptor 发给外部 Rate Limit Service（RLS），由服务协调全局额度；descriptor 键和值、domain、服务端规则要对应。超过限制通常返回 429；RLS 调用失败则按 `failure_mode_deny` 处理，不能把故障响应当作额度耗尽。[Rate limit filter](https://www.envoyproxy.io/docs/envoy/latest/configuration/http/http_filters/rate_limit_filter)

全局限流并非每个方案都采用逐请求 RLS：官方也描述 quota 模型。先学逐请求 RLS，再比较 quota 与其依赖。入口粗限流加全局细限流可减少外部服务压力，但不是将两个数字简单相加。[全局架构](https://www.envoyproxy.io/docs/envoy/latest/intro/arch_overview/other_features/global_rate_limiting.html)

## 从静态配置走向 xDS

xDS 是一组动态配置 API：LDS 提供 Listener，RDS 提供路由，CDS 提供 Cluster，EDS 提供 Endpoint；ADS 可在同一 gRPC 流中传送多类资源。控制平面发布配置，Envoy 作为数据平面接收并处理请求。更新必须关注资源依赖、版本、ACK/NACK 和生效状态；控制平面发出不等于流量已经按新配置运行。[xDS 概览](https://www.envoyproxy.io/docs/envoy/latest/intro/arch_overview/operations/dynamic_configuration.html)

源码阅读从单个过滤器入手：配置 proto → 工厂与请求入口 → 成功/失败分支 → 对应单元测试，再追踪 HCM 和 router。完整源码目录不是学习前置下载项。[阅读入口](sources.md#源码阅读入口)
