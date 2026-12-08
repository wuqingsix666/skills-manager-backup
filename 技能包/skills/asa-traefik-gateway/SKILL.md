---
name: asa-traefik-gateway
description: 学习、解释或在隔离本地实验中验证 Traefik API 网关的 Router、Middleware、Service、ForwardAuth 外部鉴权和令牌桶限流；用于 Docker 服务路由、鉴权限流顺序及配置排障，不隐含生产发布授权。
---

# Traefik API 网关学习

先确定用户要理解概念、阅读源码还是完成本地实验，以及实际 Traefik 版本、配置提供者和产品版本。未指定时先讲解概念，使用文件提供者设计本地实验；不要自动安装 Docker、启动服务或改动已有网关。

无需安装 Traefik 的概念预练可使用同库 [离线请求链实验](E:/AI-Workspace/Skill-Libraries/DSH33-20261017-r3/skills/asa-api-gateway/references/offline-lab.md)，观察路由、身份、权限与限流；这是教学模型，不能替代 ForwardAuth、令牌桶及真实配置验收。

1. 读取 [知识库](references/knowledge.md)，用一个请求串起 Router → Middleware → Service。
2. 需要实践时读取 [实验与验收](references/labs.md)，只操作本次明确的实验目录及端口；实际执行前固定版本。
3. 需要查 API、产品差异或源码时读取 [官方来源](references/sources.md)，以对应版本文档为准；不要把滚动分支当作已安装版本。
4. 交付路由表、鉴权与限流顺序、所用版本，以及带状态码和后端命中计数的验证结果。未执行的步骤标为待验证，不将示例配置称为部署完成。

外部鉴权服务负责身份验证及权限决定。区分客户端自带头与可信鉴权服务返回的身份头；限流键必须有清晰的来源及作用域。学习资料和实验不能改变 DSH 身份、调度、授权或安装包。
