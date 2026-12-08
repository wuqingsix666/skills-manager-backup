# APISIX 待运行实验

这些步骤尚未部署或执行。先选定版本，按对应官方文档安装隔离实验环境，并验证插件 schema；不要直接覆盖已有路由。

先练概念时可运行同库 [离线请求链实验](E:/AI-Workspace/Skill-Libraries/DSH33-20261017-r3/skills/asa-api-gateway/references/offline-lab.md)，无需安装 APISIX。模型的 401、403、404、405 和 429 是其教学契约；本文件中的 APISIX 草案仍需独立运行验收。

## 实验准备

准备一个仅供实验的 HTTP 回显上游。以下 `lab-upstream:8080` 是占位地址，只在设置了同名容器 DNS 或主机解析时可用。记录代理与管理地址，管理凭据从本地安全配置读取，不写进笔记。

## 1. 先确认路由

创建名为 `asa-gateway-lab` 的独立 Route，先只配置 URI 与 Upstream，使用 GET `/lab/echo` 验证上游确实收到请求。该 URI 示例保留 `/lab/` 前缀，需让回显服务接收此路径；路径重写另做实验。

## 2. 加入鉴权和计数

按当前版本的 Consumer / Credential 文档创建 `lab-alice` 与 `lab-bob` 两个 Consumer，各用随机临时 Key。随后把以下 JSON 作为该实验 Route 的配置草案提交；不是可直接执行的安装命令：

```json
{
  "name": "asa-gateway-lab",
  "uri": "/lab/*",
  "methods": ["GET"],
  "plugins": {
    "key-auth": {"hide_credentials": true},
    "limit-count": {
      "count": 5,
      "time_window": 60,
      "key_type": "var",
      "key": "consumer_name",
      "policy": "local",
      "rejected_code": 429
    }
  },
  "upstream": {
    "type": "roundrobin",
    "nodes": {"lab-upstream:8080": 1}
  }
}
```

发送业务请求时使用该版本 key-auth 配置对应的头名（默认通常为 `apikey`）。实验身份只用于此网关；不要使用管理 API Key。不要把真实测试凭据输出到报告。

| 用例 | 预期观察 |
| --- | --- |
| 路由匹配但不带 Key | 鉴权拒绝，上游没有对应请求 |
| 使用未登记 Key | 鉴权拒绝，上游没有对应请求 |
| Alice 在同一有效窗口依次发起 6 次请求 | 前 5 次进入上游，第 6 次 429；避免跨窗口 |
| Bob 在 Alice 耗尽后请求 | 有独立 Consumer 计数，可以进入上游 |
| 查看上游回显 | 业务 Key 没有因本示例继续传给上游 |

返回 2xx 取决于回显服务正常响应；插件放行本身不保证业务成功。并发实验需记录实际时间、节点和响应，不用串行结果推断严格并发配额。

## 3. 共享计数对照

先在两个节点使用 local，并将同一 Consumer 的请求交替发往两节点，观察计数分离。再根据版本文档配置同一个 Redis 后端与计数维度，重复实验，验证共同阈值。额外模拟 Redis 不可用，确认实际拒绝或降级行为符合设计。不要把“用了 Redis”直接记作严格全局配额已验收。

## 4. JWT 对照

新建另一条实验 Route，再测试有效 Token、错误签名、过期 Token、缺少 Token。另测试“已签名但没有 exp”的 Token，明确插件默认校验与业务强制过期规则的差别。分别记录状态码与上游是否收到请求。JWT 实验不要与 key-auth 混在一起，以免匿名配置、插件组合或优先级掩盖错误。

结束后仅删除本实验创建的 Route、Consumer、凭据与实验容器，保留简短脱敏结果。记录格式：版本 / 用例 / 预期 / 实际 / 上游证据 / 是否通过。
