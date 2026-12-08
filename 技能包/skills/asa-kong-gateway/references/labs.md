# Kong 待运行实验

以下是隔离环境实验草案，尚未部署或执行。先确认 Kong 版本与所选拓扑支持字段；不要覆盖真实服务或现有声明式配置。

先练概念时可运行同库 [离线请求链实验](E:/AI-Workspace/Skill-Libraries/DSH33-20261017-r3/skills/asa-api-gateway/references/offline-lab.md)，无需安装 Kong。模型的响应码和计数行为是教学契约；本文件中的 Kong 配置及拓扑仍需独立运行验收。

## 1. 建立请求路径

准备一个回显上游 `lab-upstream:8080`，此地址需由实验网络解析。创建一个独立 Service 与 Route，先不添加插件。对 GET `/lab/echo` 发请求，确认实际转发路径及响应。不要把容器内 127.0.0.1 当成另一个服务地址。

## 2. DB-less 配置草案

下面用声明式配置表达对象关系；不是一键安装脚本。两个 Key 占位符必须替换成不同的随机临时测试值，并只保存在本地实验配置中。先按实际版本的 schema 检查，再使用该版本支持的声明式加载方式。

```yaml
_format_version: "3.0"
services:
  - name: asa-gateway-lab
    url: http://lab-upstream:8080
    routes:
      - name: asa-gateway-lab-route
        paths: ["/lab"]
        methods: ["GET"]
        strip_path: true
    plugins:
      - name: key-auth
        config:
          key_names: ["apikey"]
          key_in_header: true
          key_in_query: false
          key_in_body: false
          hide_credentials: true
      - name: rate-limiting
        config:
          minute: 5
          limit_by: consumer
          policy: local
consumers:
  - username: lab-alice
    keyauth_credentials:
      - key: REPLACE_WITH_ALICE_LOCAL_TEST_KEY
  - username: lab-bob
    keyauth_credentials:
      - key: REPLACE_WITH_BOB_LOCAL_TEST_KEY
```

这里 Route 去掉 `/lab` 前缀，GET `/lab/echo` 应对应上游 `/echo`；以实际网关版本的转发与回显结果核验。API Key 使用 `apikey` 请求头。传统数据库模式可创建等价对象，但不要把 DB-less 配置更新方式当作所有拓扑都可用。

| 用例 | 预期观察 |
| --- | --- |
| 不带 Key 或带未知 Key | 401，上游没有该次业务请求 |
| Alice 发送有效 Key | 上游收到请求，业务状态由上游决定 |
| Alice 在同一计数窗口内顺序请求 6 次 | 第 6 次达到限额并收到 429；避免跨窗口 |
| Bob 在 Alice 超限后请求 | 独立 Consumer 计数仍可放行 |
| 查看回显请求 | `apikey` 不因本配置继续传给上游 |
| 使用 POST 同路径 | 不匹配这条仅允许 GET 的 Route |

实验前保证没有其他全局插件或匿名回退影响结果。记录网关响应与上游证据，不能用“有效 Key 返回一次 200”替代完整鉴权验收。

## 3. 分布式计数

用两个 local 节点交替接收同一 Consumer 的请求，观察各节点的额度。再按版本文档接入共享 Redis，明确同步参数后复测，比较共同阈值。增加并发和 Redis 中断用例，记录可能超额与故障行为；不要只因策略名称是 redis 就声称严格一致。

## 4. 作用域对照

复制一条实验 Route 到同一 Service，比较 Service 级插件对两条 Route 的影响。然后在独立配置中研究 Route 级覆盖行为。一次只改变一个作用域，用响应与配置快照解释差异，不凭对象名称猜优先级。

结束仅清理本实验创建的对象与容器。脱敏报告记录：版本 / 拓扑 / 插件作用域 / 用例 / 预期 / 实际 / 上游证据 / 是否通过；不要保存测试 Key。
