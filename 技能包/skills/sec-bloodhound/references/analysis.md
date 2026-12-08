# BloodHound CE：项目分析

## 定位与能力范围

BloodHound 当前社区版的图分析与 API 适配，覆盖收集数据导入、实体/边、最短路径、Cypher、保存查询和图 schema；优先使用已有采集资料。

## 架构与核心流程

React/Sigma.js 前端与 Go REST 后端组成单体应用，使用 PostgreSQL 应用数据库和 Neo4j 图数据库；SharpHound、AzureHound 是独立 collectors。OpenGraph 扩展身份平台关系。

## 输入与输出

| 项目 | 内容 |
|---|---|
| 输入 | 已导出的 collector 数据、CE 图/路径/查询结果、schema、采集范围/时间和修复目标。 |
| 输出 | 图质量与覆盖报告、逐边路径解释、最小控制点/修复排序、REST 集成和查询说明。 |

## 依赖与适配

PostgreSQL、Neo4j、Go/前端工程与匹配的 collectors；collector 主仓库和当前运行服务的权限模型需单独核对。

## 适用与限制

路径依赖完整且及时的数据。最短路径不是最低成本或必然可执行路径；历史 session 边可能过期。数据库清空、导入、修改 schema/用户等 API 是变更，不自动调用。

完整能力以未改写的上游源码归档为准；这里是经过归纳的任务适配层，不声称对每个模块做过实机验证。外部 wiki、独立仓库、子模块、Git LFS 对象与发布二进制不因主仓库 ZIP 自动包含。

## 已审阅的固定来源

- [README.md](evidence/README.md)（53 行）：[固定提交原文](https://github.com/SpecterOps/BloodHound/blob/b5fd3e32062c973d9a9c2494fa4e420bf1008972/README.md)。
- [cmd/api/src/api/registration/v2.go](evidence/cmd/api/src/api/registration/v2.go)（373 行）：[固定提交原文](https://github.com/SpecterOps/BloodHound/blob/b5fd3e32062c973d9a9c2494fa4e420bf1008972/cmd/api/src/api/registration/v2.go)。
- [cmd/api/src/api/v2/pathfinding.go](evidence/cmd/api/src/api/v2/pathfinding.go)（362 行）：[固定提交原文](https://github.com/SpecterOps/BloodHound/blob/b5fd3e32062c973d9a9c2494fa4e420bf1008972/cmd/api/src/api/v2/pathfinding.go)。
- [cmd/api/src/api/v2/search.go](evidence/cmd/api/src/api/v2/search.go)（278 行）：[固定提交原文](https://github.com/SpecterOps/BloodHound/blob/b5fd3e32062c973d9a9c2494fa4e420bf1008972/cmd/api/src/api/v2/search.go)。

归档文件表与依赖边界另见 [upstream-index.md](upstream-index.md) 和 [provenance.json](../upstream/provenance.json)。
