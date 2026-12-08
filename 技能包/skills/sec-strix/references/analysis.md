# Strix：独立项目分析

[usestrix/strix](https://github.com/usestrix/strix/tree/62b496430da5df5e9e79a190e7af6f92529883a3)，固定提交 `62b496430da5df5e9e79a190e7af6f92529883a3`，快照日期 2026-10-09。

Strix 是自主多 Agent 渗透评估工具，README.md:44-58 描述动态测试、验证与修复；项目同时提供本地 CLI、Docker 运行环境、viewer、cloud CLI 和九个 SKILL.md（:127-137）。不是仅有提示文本的 wrapper，也不是本地所有能力完全离线。
本地 Agent 借助代理、浏览器、终端/Python、知识/报告工具协调；runtime 负责执行隔离。可给代码仓库、Web URL、多个目标或 API 合约；扩展 MCP 将用户指定服务工具暴露给 Agent，范围需明确。
输入是代码、URL、OpenAPI/Postman、任务指令和身份配置。结果写入 `strix_runs/<run-name>`（README.md:95），包含 findings 与运行记录，可通过本地 viewer 查看；CI 非交互退出状态可用于门禁，需区分运行错误与发现漏洞。
pyproject.toml:7 要求 Python >=3.12，:57-58 定义 `strix` CLI；本地评估要求运行中的 Docker 和模型配置。托管云、企业能力与 OSS 的控制/数据边界不同。扫描和模型调用有时间、网络、费用与变更影响，Agent 宣称验证不替代复核。
适合持续 Web/API/源码评估与开发集成；不是专业二进制反编译或密码学万能解题器。源码 ZIP 不包含 Docker image、模型、云端数据和外部 MCP 服务。

## 原始证据

本文引用的文件路径均相对于该上游仓库，行号来自固定快照。可读副本位于 `references/upstream/`；未展开的大文件在 ZIP 内。路径与内容可用工具接口页的自带 helper 核验。

## 继续查阅

完整固定提交源码和可读资料路径见 [上游文件索引](upstream-index.md)，来源与校验见 [provenance](../upstream/provenance.json)。离线列举、检索、读取与导出方法统一见 [工具调用说明](tool-calls.md)。外部链接、子模块或发行附件若未入档，只有指针，不能视为已镜像。
