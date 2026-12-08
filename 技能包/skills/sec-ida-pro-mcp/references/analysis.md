# IDA Pro MCP：独立项目分析

[mrexodia/ida-pro-mcp](https://github.com/mrexodia/ida-pro-mcp/tree/c133c3853faa111a9b00ee615c013b720d0c4acd)，固定提交 `c133c3853faa111a9b00ee615c013b720d0c4acd`，快照日期 2026-10-09。

该项目连接 IDA Pro 与 MCP 客户端，同时保存 IDAPython Skill。README.md:4 已建议官方 HexRaysSA/ida-mcp；:92 写明旧 GUI MCP plugin 将弃用，推荐 idalib-mcp。不能因项目仍高 Stars 就描述为无条件首选或忽略迁移方向。
架构包含 GUI 内插件、标准 MCP 客户端及 headless idalib supervisor。headless 每个数据库独立 worker，host-local discovery 可让新 supervisor 复用已有 worker；idle TTL、max-workers 与显式数据库 ID 决定资源生命周期。
输入为本地可解析二进制/IDA 数据库、函数或地址、类型和会话 ID；输出为反汇编/伪代码、交叉引用、结构信息及数据库操作结果。反编译是近似表示，混淆、类型不全、缺失符号可能造成误读。
README.md:16-18 要求 Python 3.11+、IDA Pro 8.3+（推荐 9），明确 IDA Free 不支持；headless 还要求 idalib 激活与 uv。此开源仓库不包含付费 IDA 或全部 Hex-Rays 反编译能力。
适合把已有 IDA 分析纳入 AI 工具工作流。所有工具调用应锁定明确 database；不能把文件路径当 session ID。可持久后台 worker 和数据库写入是实际状态变化，需要记录而非只看聊天成功消息。

## 原始证据

本文引用的文件路径均相对于该上游仓库，行号来自固定快照。可读副本位于 `references/upstream/`；未展开的大文件在 ZIP 内。路径与内容可用工具接口页的自带 helper 核验。

## 继续查阅

完整固定提交源码和可读资料路径见 [上游文件索引](upstream-index.md)，来源与校验见 [provenance](../upstream/provenance.json)。离线列举、检索、读取与导出方法统一见 [工具调用说明](tool-calls.md)。外部链接、子模块或发行附件若未入档，只有指针，不能视为已镜像。
