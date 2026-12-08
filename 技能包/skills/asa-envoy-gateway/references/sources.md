# Envoy 官方来源

核对日期：2026-10-11。原创学习摘记，未复制完整手册、源码或第三方技能。核对时 `latest` 文档标记 1.40.0-dev；落地前改用所选稳定版本文档。没有在本机部署 Envoy、外部鉴权或 RLS。

## 仓库与文档

- [Envoy Proxy 仓库](https://github.com/envoyproxy/envoy)
- [Envoy Proxy 发行版本](https://github.com/envoyproxy/envoy/releases)
- [HCM 架构](https://www.envoyproxy.io/docs/envoy/latest/intro/arch_overview/http/http_connection_management.html)
- [JWT Authentication](https://www.envoyproxy.io/docs/envoy/latest/configuration/http/http_filters/jwt_authn_filter.html)
- [JWT v3 配置参考](https://www.envoyproxy.io/docs/envoy/latest/api-v3/extensions/filters/http/jwt_authn/v3/config.proto.html)
- [External Authorization](https://www.envoyproxy.io/docs/envoy/latest/configuration/http/http_filters/ext_authz_filter.html)
- [HTTP Local Rate Limit](https://www.envoyproxy.io/docs/envoy/latest/configuration/http/http_filters/local_rate_limit_filter.html)
- [HTTP Rate Limit Filter](https://www.envoyproxy.io/docs/envoy/latest/configuration/http/http_filters/rate_limit_filter)
- [Global Rate Limiting 架构](https://www.envoyproxy.io/docs/envoy/latest/intro/arch_overview/other_features/global_rate_limiting.html)
- [xDS 配置概览](https://www.envoyproxy.io/docs/envoy/latest/intro/arch_overview/operations/dynamic_configuration.html)
- [Envoy Gateway 独立项目](https://github.com/envoyproxy/gateway)
- [Envoy Gateway 限流概念](https://gateway.envoyproxy.io/docs/concepts/rate-limiting/)

## 源码阅读入口

以下官方滚动 `main` 链接仅用于定位。读代码前切到所选发行 tag 并记录 commit；对照同目录工厂、配置 proto 与测试，不混用开发分支行为和稳定版本行为。

- [JWT 过滤器](https://github.com/envoyproxy/envoy/blob/main/source/extensions/filters/http/jwt_authn/filter.cc)
- [外部鉴权过滤器](https://github.com/envoyproxy/envoy/blob/main/source/extensions/filters/http/ext_authz/ext_authz.cc)
- [本地限流过滤器](https://github.com/envoyproxy/envoy/blob/main/source/extensions/filters/http/local_ratelimit/local_ratelimit.cc)
- [全局 RLS 请求过滤器](https://github.com/envoyproxy/envoy/blob/main/source/extensions/filters/http/ratelimit/ratelimit.cc)

阅读任务：定位接收请求、暂停等待外部响应、放行、拒绝与统计增量的路径，解释各配置的控制范围。仅阅读入口不代表已完成源码审计。若以后复制上游代码或资源，另行保留许可证和署名。
