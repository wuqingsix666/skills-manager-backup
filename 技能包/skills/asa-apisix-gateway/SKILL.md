---
name: asa-apisix-gateway
description: 学习、配置或排查 Apache APISIX 的接口路由、API Key 与 JWT 鉴权、请求限流，并指导阅读官方插件源码。适用于明确提到 APISIX 的网关任务。
---

# Apache APISIX 网关

先确定目标是学习讲解、配置草案、源码阅读还是现有环境排障。读取 [知识库](references/knowledge.md) 中相关主题；需要实验时读取 [实验与验收](references/labs.md)。官方入口与资料核对日期在 [来源](references/sources.md)。

无需安装 APISIX 的概念预练可使用同库 [离线请求链实验](E:/AI-Workspace/Skill-Libraries/DSH33-20261017-r3/skills/asa-api-gateway/references/offline-lab.md)，观察路由、身份、权限与限流；这是教学模型，不能替代 APISIX 插件及运行版本验收。

## 工作方式

- 说明请求匹配哪个 Route、执行哪些插件、选择哪个 Upstream；把调用者 Consumer 与管理接口凭据分开。
- 写配置前确认实际 APISIX 版本、部署模式、插件 schema、代理与管理监听地址。在线文档和 master 源码不是用户安装版本的保证。
- 鉴权需要验证身份，业务权限还需要明确授权规则。JWT 解码不等于验签；检查实际算法、密钥来源与有效期，不能假定所有业务声明都会自动验证。
- 限流先确定计数维度、时间窗与存储策略。单节点内存计数不代表多节点共同配额；需要共享计数时单独设计 Redis、故障行为和跨实例验收。
- 配置草案保留占位符。执行用户已授权的配置变更前读取现状并保留可回滚副本；学习任务只给实验方案，不自行启动服务或修改真实网关。
- 排障先比较路径、Host、方法、插件响应与上游日志。用脱敏的请求 ID 关联证据，避免记录 API Key、JWT 和管理凭据。

交付时说明所用版本依据、配置作用域、预期响应和验证结果。没有实际执行的步骤明确标记为“待运行实验”，不把示例写成已部署或验收通过。
