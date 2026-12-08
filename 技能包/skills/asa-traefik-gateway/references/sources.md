# Traefik 官方来源

核对日期：2026-10-11。内容为原创学习摘记，没有复制完整手册、源码或第三方技能。文档 v3.5 是本资料核对基线，使用其他版本须重新核对。

## 官方仓库与文档

- [官方 GitHub 仓库](https://github.com/traefik/traefik)
- [发行版本](https://github.com/traefik/traefik/releases)
- [HTTP Router](https://doc.traefik.io/traefik/v3.5/reference/routing-configuration/http/routing/router/)
- [HTTP Service](https://doc.traefik.io/traefik/v3.5/reference/routing-configuration/http/load-balancing/service/)
- [ForwardAuth](https://doc.traefik.io/traefik/v3.5/reference/routing-configuration/http/middlewares/forwardauth/)
- [RateLimit：令牌桶与 Redis](https://doc.traefik.io/traefik/v3.5/reference/routing-configuration/http/middlewares/ratelimit/)
- [DistributedRateLimit：页面标记 Hub 专属](https://doc.traefik.io/traefik/reference/routing-configuration/http/middlewares/distributed-ratelimit/)

## 源码阅读入口

以下为官方滚动 `master` 链接，只用于定位。读代码和调试前切换到实际运行版本的 tag，并记录 commit；文件路径未来可能改变。

- [中间件配置结构](https://github.com/traefik/traefik/blob/master/pkg/config/dynamic/middlewares.go)
- [ForwardAuth 请求处理](https://github.com/traefik/traefik/blob/master/pkg/middlewares/auth/forward.go)
- [RateLimit 入口](https://github.com/traefik/traefik/blob/master/pkg/middlewares/ratelimiter/rate_limiter.go)

阅读任务：从配置字段追到构造函数、成功/拒绝分支及同目录测试，解释配置如何改变请求。仅阅读入口不代表已完成源码审计。若以后复制上游代码或资源，另行保留相应许可证和署名。
