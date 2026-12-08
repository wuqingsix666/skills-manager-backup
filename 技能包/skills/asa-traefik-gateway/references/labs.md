# Traefik 本地实验与验收

本文件是学习方案，尚未在本机实际运行。仅使用新建实验目录、回环地址及虚构凭据；不要替换现有 DSH 或网站配置。先选择准确发行版本及对应官方文档，记录版本号与配置文件摘要。

先练概念时可运行同库 [离线请求链实验](E:/AI-Workspace/Skill-Libraries/DSH33-20261017-r3/skills/asa-api-gateway/references/offline-lab.md)，无需安装 Traefik。模型使用固定窗口；不能用其结果证明本文件的 ForwardAuth 或令牌桶限流已通过。

## 实验拓扑

- 网关：`127.0.0.1:9080`。
- 自建回显后端：`127.0.0.1:9081`，记录路径及请求次数，不记录 Authorization 内容。
- 自建鉴权模拟服务：`127.0.0.1:9082/check`；仅固定实验凭据返回 204 及 `X-Lab-Subject: student-a`，缺失或错误凭据返回 401。它不是可用于生产的身份系统。

容器里 `127.0.0.1` 指容器自身；若采用容器网络，应换成实验服务名，网关发布端口仍只绑定宿主回环。下方示意针对三个原生本地进程，未包含模拟服务代码和启动命令。

## 配置示意

静态文件 `traefik.yml`：

```yaml
entryPoints:
  lab:
    address: "127.0.0.1:9080"
providers:
  file:
    filename: "./dynamic.yml"
accessLog: {}
```

动态文件 `dynamic.yml`：

```yaml
http:
  routers:
    lab-api:
      entryPoints: [lab]
      rule: 'Path(`/api`) || PathPrefix(`/api/`)'
      middlewares: [lab-auth, lab-rate]
      service: lab-backend
  middlewares:
    lab-auth:
      forwardAuth:
        address: "http://127.0.0.1:9082/check"
        trustForwardHeader: false
        authRequestHeaders: [Authorization]
        authResponseHeaders: [X-Lab-Subject]
    lab-rate:
      rateLimit:
        average: 2
        period: 1s
        burst: 2
  services:
    lab-backend:
      loadBalancer:
        servers:
          - url: "http://127.0.0.1:9081"
```

这是无 Redis 的单实例基础实验。限流按默认来源 IP 分桶，因此同一机器的多名用户共享这个桶；不能据此声称已按用户计费。需要身份分桶时，在确认实际版本支持后选择可信身份头，并处理身份缺失情况。

## 小流量验证

每组前让桶恢复，只发有限请求。先验证路由和鉴权，再验证限流，以免前一组的限流状态影响结论。

| 操作 | 应观察到什么 |
|---|---|
| 请求 `/unknown` 或 `/apix` | 不应进入 `lab-api`；后端计数不增加 |
| `/api` 不带凭据 | 鉴权服务返回 401；后端计数不增加 |
| `/api` 带正确实验凭据 | 后端收到原始路径；可信身份头来自鉴权响应 |
| 客户端伪造同名身份头但不带凭据 | 仍被拒绝，不能依赖身份头绕过鉴权 |
| 正确凭据短时间连续发约 6 次 | 一部分通过、一部分被限流；记录实际状态码和时间，不把补桶期间的数量硬写成固定值 |
| 等待补充令牌后再请求 | 请求恢复通过 |
| 停止鉴权服务 | 不应继续进入后端；记录实际故障响应，不把它称为“用户无权限” |

Windows 可用 `curl.exe -i http://127.0.0.1:9080/api` 检查响应；实验凭据仅在本地临时使用，不贴入真实令牌。访问日志、鉴权模拟日志和后端计数应能对应同一次请求。

进阶实验才增加第二个网关实例：先记录内存桶独立现象，再按对应版本文档配置同一 Redis 及相同分桶策略，验证合计额度；另测 Redis 失联时的实际行为。不要把“配置文件包含 Redis 字段”当作分布式验收通过。

验收报告记录版本、配置摘要、每项预期与实际、请求数、时间窗口和剩余问题。完成后只停止本实验创建的进程，删除前确认目录归属；保留既有网关与项目。
