---
name: asa-kong-gateway
description: 学习、配置或排查 Kong Gateway 的 Service、Route、Consumer、Key Auth 和 Rate Limiting，比较网关拓扑与官方插件源码。适用于明确提到 Kong 的 API 网关任务。
---

# Kong Gateway

按需读取 [知识库](references/knowledge.md)、[实验与验收](references/labs.md) 与 [官方来源](references/sources.md)。目标是把路由、身份和流量策略解释成可观察的请求行为。

无需安装 Kong 的概念预练可使用同库 [离线请求链实验](E:/AI-Workspace/Skill-Libraries/DSH33-20261017-r3/skills/asa-api-gateway/references/offline-lab.md)，观察路由、身份、权限与限流；这是教学模型，不能替代 Kong 插件及拓扑验收。

## 工作方式

- 写配置前明确实际版本、开源或商业发行、传统数据库 / DB-less / hybrid 拓扑，以及所用 router 模式。文档中的 Konnect 或商业功能不能推断为本地开源发行自带。
- 从 Service 与 Route 开始，加入 Consumer 凭据和插件。说明插件挂在哪个作用域，以及是否存在覆盖或匿名身份配置。
- Key Auth 证明身份，具体业务访问权限需要额外规则。优先使用请求头传凭据；Key 与管理端口凭据分开，日志只保留脱敏身份或请求 ID。
- 限流先确定按 Consumer、IP 还是其他维度，以及所需一致性。local 是节点内存计数；cluster 与 redis 的可用性和同步行为需根据版本、拓扑核验。
- 配置草案使用占位地址和临时测试凭据；学习讲解不启动服务或修改真实网关。用户已授权的变更先读取配置、保留回滚依据，再只修改对应对象。
- 排障依据实际请求字段、网关响应与上游日志，避免把路径重写问题误认为鉴权故障，或把本地限流误认为共享配额。

交付时区分草案、实际执行和已验证结果；未运行的实验明确标记。不要因为插件文档出现某个功能，就承诺用户当前发行版本具备它。
