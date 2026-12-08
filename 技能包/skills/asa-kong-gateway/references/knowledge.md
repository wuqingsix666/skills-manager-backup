# Kong：对象关系、鉴权与限流知识库

资料核对日期：2026-10-11。本库为官方资料的原创学习笔记，不是完整手册。Kong 文档同时涉及不同发行版本与 Konnect；应用配置时核验本地镜像、许可证、插件 schema 和拓扑。

## 四个常见对象

| 对象 | 学习问题 |
| --- | --- |
| Service | 实际要代理哪个协议、主机、端口和路径？ |
| Route | 请求的 Host、路径、方法等是否匹配？ |
| Consumer | 请求来自哪个登记调用者？ |
| Plugin | 在哪个作用域实施鉴权、限流或其他策略？ |

同一个 Service 可以被多个 Route 引用。先追踪一个请求匹配结果和最终上游 URL，再研究复杂路由表达式。`strip_path`、Service path 和 router 模式会影响转发结果；不要只看浏览器地址判断上游收到的路径。[Route 官方文档](https://developer.konghq.com/gateway/entities/route/)

## Key Auth

给 Consumer 创建 Key Auth 凭据，把插件附加到实验 Service 或 Route。缺 Key 和未知 Key 应被拒绝；有效 Key 才可继续代理。建议只启用实际需要的凭据位置，并开启凭据隐藏。请求头比 URL 参数更不容易通过浏览历史与访问日志意外传播；日志仍需要脱敏。

身份验证和业务授权是两步：持有有效 Key 并不天然拥有所有接口权限。需要组权限时再研究 ACL 等授权机制。Konnect 的身份管理扩展不应直接套到普通本地 Consumer 实验。[Key Auth 官方文档](https://developer.konghq.com/plugins/key-auth/)

## Rate Limiting 的三种存储策略

- `local`：节点内存计数，容易做单节点实验；多节点各自计数，不能作为统一全局额度。
- `cluster`：使用网关数据存储共享计数，受部署拓扑限制；不要套用于 DB-less、hybrid 或 Konnect 而不核验支持情况。
- `redis`：使用共享 Redis，适合多节点对照实验。仍需确认同步配置、超限窗口和 Redis 故障行为；异步同步可能存在临时超额。

标准 Rate Limiting 与 Rate Limiting Advanced 的能力不同，滑动窗口、Redis 拓扑或高级能力需查看具体插件与发行说明。网关限流适合保护服务，不能独自承担精确付费权益记账。[官方策略说明](https://developer.konghq.com/plugins/rate-limiting/)

## 拓扑与配置入口

传统数据库模式通常可通过 Admin API 管理对象；DB-less 以声明式配置为中心；hybrid 分离控制面和数据面。不要把三种模式的配置更新方法混用。管理接口只在本地或隔离管理网络访问，业务 Key 不能用来管理网关。

## 官方源码阅读入口

在实际版本的 release tag 中打开对应文件；以下 master 链接仅作导航：

1. [Key Auth handler](https://github.com/Kong/kong/blob/master/kong/plugins/key-auth/handler.lua)：按“找凭据 → 查 Consumer / 缓存 → 拒绝或放行 → 设置上游身份”追踪。
2. [Key Auth schema](https://github.com/Kong/kong/blob/master/kong/plugins/key-auth/schema.lua)：验证字段名称、默认值和支持的凭据位置。
3. [Rate Limiting handler](https://github.com/Kong/kong/blob/master/kong/plugins/rate-limiting/handler.lua)：定位计数维度、策略调用、超限响应与响应头。
4. [Rate Limiting schema](https://github.com/Kong/kong/blob/master/kong/plugins/rate-limiting/schema.lua)：比较策略与拓扑限制，再顺着同 tag 的 policies 模块和测试阅读。

读代码时为每一步写出“输入、决定、输出”。插件文件变动时以选定 tag 的目录为准，不依赖固定行号。

## 常见误判

| 观察 | 应补充的证据 |
| --- | --- |
| 404 | 网关未匹配还是上游路径不存在？ |
| 401 | Key 是否在启用的位置、凭据是否同步、是否配置匿名回退？ |
| 429 | 哪个插件、哪段窗口、哪个计数维度触发？ |
| 单节点可用、扩容后限额增加 | 是否 local，是否按 IP 或共享消费者计数？ |
| 启用插件后结果没变 | 作用域、插件实例冲突、数据面配置版本是否正确？ |
