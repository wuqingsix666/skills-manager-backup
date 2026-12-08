# Envoy 本地实验与验收

这是一份未执行的学习方案。下方仅展示过滤器片段，不是完整可运行 bootstrap。真正执行时先选准确稳定发行版本，按对应文档补齐 Listener、HCM、Route、Cluster、Endpoint；随后配置校验与流量测试分开记录。

先练概念时可运行同库 [离线请求链实验](E:/AI-Workspace/Skill-Libraries/DSH33-20261017-r3/skills/asa-api-gateway/references/offline-lab.md)，无需安装 Envoy。模型不执行 JWT、ext_authz 或 RLS；本文件的真实过滤器和多实例实验仍未验收。

## 分步实验

1. 在新实验目录建立仅监听 `127.0.0.1:10000` 的网关及回显后端；先以 `/api` 路由转发，后端输出固定标记并增加命中计数。
2. 添加 JWT 过滤器，使用本实验新生成的密钥和短期令牌；配置固定 issuer、audience，选择该版本支持且与验证密钥匹配的签名算法，并明确 token 只从 Authorization 头获取。不要使用真实账号令牌或把签名私钥写进日志。
3. 添加本地限流，先测试进程内共享桶。测试身份验证与限流时分别恢复桶，避免 JWT 拒绝与限流混淆。
4. 再加入自建 ext_authz 服务，模拟允许、拒绝和超时，观察后端计数及鉴权指标。
5. 最后才扩展双网关加自建 RLS，核对 descriptor 和服务端规则，并比较独立本地额度与共享额度。

管理接口如需启用，仅绑定回环地址，不暴露到公网。容器内回环地址属于容器自身；使用容器时须调整上游服务名，宿主发布端口仍绑定回环。

## JWT 过滤器片段

放入 HCM 的 `http_filters`，位于 ext_authz 及 router 前。`lab-jwks.json` 只包含本实验的验证公钥；完整 provider 需按实际版本补充和校验。

```yaml
- name: envoy.filters.http.jwt_authn
  typed_config:
    "@type": type.googleapis.com/envoy.extensions.filters.http.jwt_authn.v3.JwtAuthentication
    providers:
      lab:
        issuer: "https://issuer.lab.invalid"
        audiences: ["gateway-lab"]
        from_headers:
          - name: Authorization
            value_prefix: "Bearer "
        local_jwks:
          filename: "./lab-jwks.json"
    rules:
      - match:
          prefix: "/api"
        requires:
          provider_name: lab
```

此处 `/api` 前缀也会包含 `/apix`，完整路由应按预期边界设置；鉴权匹配范围不得小于受保护路由范围。JWT 校验要求与业务路由分别检查。

## 本地限流过滤器片段

这是 HCM HTTP 过滤器级的单桶示意，不表示每用户额度：

```yaml
- name: envoy.filters.http.local_ratelimit
  typed_config:
    "@type": type.googleapis.com/envoy.extensions.filters.http.local_ratelimit.v3.LocalRateLimit
    stat_prefix: lab_local_limit
    token_bucket:
      max_tokens: 2
      tokens_per_fill: 2
      fill_interval: 1s
    filter_enabled:
      default_value:
        numerator: 100
        denominator: HUNDRED
    filter_enforced:
      default_value:
        numerator: 100
        denominator: HUNDRED
```

HCM 链末尾仍须有正确配置的 `envoy.filters.http.router`。添加 ext_authz 时单独定义其上游 Cluster、超时和失败策略；添加全局限流时单独定义 RLS Cluster、domain 和路由 descriptor，不将这些部分默认为存在。

## 可观察验收目标

| 用例 | 预期与证据 |
|---|---|
| 未匹配路径 | 无受保护后端命中；记录实际未匹配响应 |
| 缺失、过期、错误 issuer/audience 的 JWT | 被身份验证层拒绝，后端计数不增加 |
| 有效 JWT | 路由正确且后端计数增加；不能单靠 HTTP 200 推断是目标后端 |
| 有效 JWT 但外部策略拒绝 | ext_authz denied 增加，后端不收到请求 |
| 外部鉴权停止或超时 | ext_authz error 增加；设置 `failure_mode_allow: false` 时后端不收到请求 |
| 小突发请求超过令牌 | 出现网关限流响应，相关限流指标增长；等待补桶后恢复 |
| 双实例仅本地桶 | 额度独立，不能声称集群总额度生效 |
| 双实例连接同一 RLS | 服务端按同一可信 descriptor 计数，合计限制与规则对应 |

每次记录版本、配置摘要、状态码、响应标记、请求数与时间，以及后端计数。过滤器统计要与访问日志配合，区分网关本地拒绝、上游返回和依赖服务故障。

配置静态校验可用对应版本的 `envoy --mode validate -c lab-envoy.yaml`；命令成功只证明配置可接受，不证明流量、授权或分布式限流已正确。若未启动实验，结果写“资料和配置示意完成，运行验收未执行”。
