# Traefik 知识库

核对日期：2026-10-11。以下以官方 v3.5 文档为学习基线，不宣称 v3.5 是最新发行版；实际配置须对应所用版本。[来源索引](sources.md)

## 请求经过什么

EntryPoint 决定接入地址；Router 按 Host、路径等规则匹配请求；Middleware 按声明顺序处理；Service 选择后端。Router 匹配路径不等于修改路径：后端要接收 `/api` 还是去掉前缀，必须单独设计。重叠路由要明确优先级并测试边界路径。参见 [HTTP Router](https://doc.traefik.io/traefik/v3.5/reference/routing-configuration/http/routing/router/) 和 [Service](https://doc.traefik.io/traefik/v3.5/reference/routing-configuration/http/load-balancing/service/)。

静态配置管理入口、提供者等启动设置；动态配置描述路由、中间件和服务。File、Docker、Kubernetes 提供者的资源命名及引用方式不同，配置片段不能直接混用。

## ForwardAuth 委托鉴权

ForwardAuth 请求外部鉴权服务。其返回 2xx 时，原请求继续；否则向调用方返回鉴权服务的响应。它不是内置 JWT 验签器，也不自动实现用户数据库。学习时把鉴权服务当成独立组件，分别验证缺凭据、无效凭据、允许、拒绝和服务故障。[官方说明](https://doc.traefik.io/traefik/v3.5/reference/routing-configuration/http/middlewares/forwardauth/)

`authRequestHeaders` 限定发送给鉴权服务的请求头；`authResponseHeaders` 决定哪些鉴权响应头覆盖后端请求中的同名头。不要直接信任用户提交的身份头，也不要为了“先跑通”信任任意转发头。后端仍负责对象级业务权限，例如用户只能读取自己的订单。

## 限流范围与产品边界

RateLimit 使用令牌桶；`average / period` 表示补充速率，`burst` 表示桶容量。它限制速率和突发，不能直接替代同时处理请求数限制。先定义按 IP、请求头还是 Host 分桶，再检查代理链上的真实来源是否可信。[RateLimit](https://doc.traefik.io/traefik/v3.5/reference/routing-configuration/http/middlewares/ratelimit/)

截至核对日，官方 v3.5 RateLimit 文档已提供 `redis` 配置：未配置 Redis 时使用实例内存，配置 Redis 可让多个实例共享限流状态。不能套用旧资料中“开源 RateLimit 永远只能单实例”的结论。启用前仍须核对实际二进制版本、配置模式、Redis 故障行为和发行说明。

另有名为 DistributedRateLimit 的中间件，其官方页面明确标记为 Traefik Hub 专属；它的 `limit`、`store.redis` 等字段不能代替 RateLimit 的 `average`、`redis`。两者分别核对，不根据名称猜产品许可。[Hub 中间件](https://doc.traefik.io/traefik/reference/routing-configuration/http/middlewares/distributed-ratelimit/)

## 顺序与排障

先鉴权再按身份限流，适合每用户配额；入口先做粗粒度 IP 限流，再鉴权，可减少外部鉴权服务负担。具体顺序应解释目标，并测同一用户、不同用户和同一出口 IP 的行为。

排障按层定位：连接失败看 EntryPoint；未命中看路由规则及优先级；拒绝看鉴权响应；429 看分桶键、速率和存储；502/504 看 Service、连接及超时。仅凭一个响应码不能证明是哪一层产生，结合访问日志与后端命中计数判断。

源码阅读顺序：在固定 tag 中看动态中间件配置结构，再看 ForwardAuth 与 RateLimit 的构造、请求处理、拒绝分支，最后对照相邻测试。不要先读整个仓库。[源码入口](sources.md#源码阅读入口)
