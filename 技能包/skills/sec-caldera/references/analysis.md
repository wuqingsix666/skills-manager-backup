# CALDERA：项目分析

## 定位与能力范围

CALDERA 核心平台的演练规划、对象/schema 和结果适配。保留异步 C2 核心、REST/Web、ability/adversary/agent/operation/planner/source 与插件关系。

## 架构与核心流程

Python 异步服务和 API v2 handlers/managers/schemas 组织核心；对象层表达 ability、adversary、agent、operation、link、fact、parser。plugins 扩展 agents、TTP、UI、报告与文档，多数是 git submodule/独立仓库。

## 输入与输出

| 项目 | 内容 |
|---|---|
| 输入 | 已有 abilities/adversaries YAML、核心/插件配置、operation/report/event logs、ATT&CK 目标与授权演练范围。 |
| 输出 | 对象/插件依赖图、逐 technique/ability 覆盖、operation 时间线、失败前提与清理/修复建议。 |

## 依赖与适配

README 指定 Linux/macOS、Python >=3.10；动态编译 agent 可依赖 Go >=1.24，v5 UI 推荐 Node >=16。插件与 fieldmanual 文档是独立版本。

## 适用与限制

主仓库 ZIP 不递归包含插件子模块内容；.gitmodules 是依赖入口。--fresh、--build、--insecure 会改变状态/构建或认证配置，不作为查看帮助的附加项。平台名称已为 apache/caldera。

完整能力以未改写的上游源码归档为准；这里是经过归纳的任务适配层，不声称对每个模块做过实机验证。外部 wiki、独立仓库、子模块、Git LFS 对象与发布二进制不因主仓库 ZIP 自动包含。

## 已审阅的固定来源

- [README.md](evidence/README.md)（177 行）：[固定提交原文](https://github.com/apache/caldera/blob/cb8d6a8160e0f4990af323a7c071d5e8482b42c7/README.md)。
- [.gitmodules](evidence/.gitmodules)（51 行）：[固定提交原文](https://github.com/apache/caldera/blob/cb8d6a8160e0f4990af323a7c071d5e8482b42c7/.gitmodules)。
- [server.py](evidence/server.py)（368 行）：[固定提交原文](https://github.com/apache/caldera/blob/cb8d6a8160e0f4990af323a7c071d5e8482b42c7/server.py)。
- [conf/default.yml](evidence/conf/default.yml)（65 行）：[固定提交原文](https://github.com/apache/caldera/blob/cb8d6a8160e0f4990af323a7c071d5e8482b42c7/conf/default.yml)。
- [app/api/v2/handlers/ability_api.py](evidence/app/api/v2/handlers/ability_api.py)（112 行）：[固定提交原文](https://github.com/apache/caldera/blob/cb8d6a8160e0f4990af323a7c071d5e8482b42c7/app/api/v2/handlers/ability_api.py)。
- [app/api/v2/handlers/base_object_api.py](evidence/app/api/v2/handlers/base_object_api.py)（148 行）：[固定提交原文](https://github.com/apache/caldera/blob/cb8d6a8160e0f4990af323a7c071d5e8482b42c7/app/api/v2/handlers/base_object_api.py)。
- [app/api/v2/handlers/health_api.py](evidence/app/api/v2/handlers/health_api.py)（35 行）：[固定提交原文](https://github.com/apache/caldera/blob/cb8d6a8160e0f4990af323a7c071d5e8482b42c7/app/api/v2/handlers/health_api.py)。
- [app/api/v2/handlers/operation_api.py](evidence/app/api/v2/handlers/operation_api.py)（382 行）：[固定提交原文](https://github.com/apache/caldera/blob/cb8d6a8160e0f4990af323a7c071d5e8482b42c7/app/api/v2/handlers/operation_api.py)。

归档文件表与依赖边界另见 [upstream-index.md](upstream-index.md) 和 [provenance.json](../upstream/provenance.json)。
