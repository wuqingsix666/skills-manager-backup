---
name: asa-envoy-gateway
description: 学习、解释或在隔离本地实验中验证 Envoy Proxy 的 Listener、HTTP Connection Manager、过滤器、Route、Cluster、JWT 验证、ext_authz 外部鉴权及本地和全局限流；用于网关架构与配置排障，不隐含生产发布授权。
---

# Envoy API 网关学习

先区分 Envoy Proxy 与 Envoy Gateway，确认实际二进制版本和使用静态配置还是控制平面。未指定时先用静态配置讲解请求链路，再设计本地实验；不要自动建立 Kubernetes 集群或修改已有服务。

无需安装 Envoy 的概念预练可使用同库 [离线请求链实验](E:/AI-Workspace/Skill-Libraries/DSH33-20261017-r3/skills/asa-api-gateway/references/offline-lab.md)，观察路由、身份、权限与限流；这是教学模型，不能替代 JWT、ext_authz、RLS 及实际过滤器验收。

1. 读取 [知识库](references/knowledge.md)，区分路由、身份验证、业务授权和限流。
2. 需要实践时读取 [实验与验收](references/labs.md)，先固定版本、生成完整配置并做配置校验，再启动明确授权的本地实验。
3. 需要 API 或源码时读取 [官方来源](references/sources.md)，将文档版本和源码 tag 对齐；滚动 `latest` 可能是开发文档。
4. 用请求结果、后端命中计数和 Envoy 指标解释通过或拒绝发生在哪一层。未运行的实验必须标为待验证，不能把静态校验称为鉴权或限流验收。

实验仅使用新建本地资源和虚构凭据。技能不改变 DSH 身份、任务编排、授权、安装包，也不把学习请求视为生产部署指令。
