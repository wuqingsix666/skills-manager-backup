# HexStrike AI：独立项目分析

[0x4m4/hexstrike-ai](https://github.com/0x4m4/hexstrike-ai/tree/d689933ff579d839c676c82b231f8e98326c5f04)，固定提交 `d689933ff579d839c676c82b231f8e98326c5f04`，快照日期 2026-10-09。

HexStrike AI 以 MCP 为 LLM 提供安全工具接口，核心为 `hexstrike_mcp.py` 客户端与 Flask `hexstrike_server.py` 后端。README 声称 150+ 工具和多 Agent 能力；本包装保存原始代码和接口，不把 README 数量当成实机验收。
MCP 函数封装请求，HTTP 后端再调用扫描、取证、二进制、云等第三方程序。另有命令/文件接口、cache、telemetry、进程管理、workflow 和 intelligence endpoints。服务可运行任意命令，不能等同只读查询系统。
输入包括目标、文件路径、命令参数和配置；输出多为 JSON 字典、工具 stdout/stderr、进程状态或报告结构。不同 wrapper 输出语义不一致，应保留原始结果。
Python 依赖在 requirements.txt，底层 nmap、nuclei、hashcat、gdb、ghidra、volatility 等须另行可用。MCP 默认后端为 127.0.0.1:8888，默认请求超时 300 秒（hexstrike_mcp.py:143-144）。服务进程与工具权限、网络边界需要单独判断。
适合已有 Linux/Kali 工具环境统一编排；限制包括工具缺失、版本参数漂移、代理超时、缓存误用、生成式策略的可靠性。完整源码保留不代表所有第三方工具、字典、CVE feed 或模型已经离线收录。

## 原始证据

本文引用的文件路径均相对于该上游仓库，行号来自固定快照。可读副本位于 `references/upstream/`；未展开的大文件在 ZIP 内。路径与内容可用工具接口页的自带 helper 核验。

## 继续查阅

完整固定提交源码和可读资料路径见 [上游文件索引](upstream-index.md)，来源与校验见 [provenance](../upstream/provenance.json)。离线列举、检索、读取与导出方法统一见 [工具调用说明](tool-calls.md)。外部链接、子模块或发行附件若未入档，只有指针，不能视为已镜像。
